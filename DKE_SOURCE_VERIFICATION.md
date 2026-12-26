# MongoDB review source verification

16 December 2026. Compared the latest available manuscript text export, saved on 15 December after the title-page edit, with the cited work. Google Docs subsequently received the author-approved CRediT and funding statements. This check concerned technical claims in the exported body and made no changes to the manuscript.

## Material corrections for the authors

Status on 20 December 2026: The author corrected the §4.1 version to 7.0.1. Both §6.1 replacements, the §7.2 mixed-workload replacement, and the author's exact §5.3 timing wording were applied and verified by comparing before-and-after manuscript exports. The existing §5.3 citation [41] is present.

| Location | Finding | Suggested wording |
|---|---|---|
| §4.1, Tao et al. [21] | The manuscript gives the version as `7.Zero.1`. The study used MongoDB **7.0.1**. Its comparison is between an index scan and a collection scan. | “In their MongoDB 7.0.1 tests, Tao et al. found that the optimizer sometimes selected an index scan when a collection scan was faster [21].” |
| §5.3, Ciumac et al. [41] | Figure 7 supports 62 s for RavenDB and 85 s for MongoDB at one million documents. The source labels the MongoDB operation inconsistently. Table 10 shows `BulkWriteAsync`, while the surrounding results prose says `insertMany`. | “For one million documents, bulk ingestion took 62 seconds in RavenDB and 85 seconds in MongoDB [41].” Retain the separate full-text-search comparison if editing the combined sentence. |
| §6.1, Pantelić et al. [47] | Section 3.6 describes one host with separate Docker containers for the components. “One instance of Docker” is ambiguous. | “The benchmark ran in separate Docker containers on a single host, without replication or sharding [47].” |
| §7.2, Ciumac et al. [41] | The article says hybrid workloads with rapid read/write transitions were “not exhaustively covered.” The manuscript says they were excluded altogether. | “The study did not comprehensively evaluate workloads that switch rapidly between read-intensive and write-intensive operations [41].” |
| §6.1, Leung and Zhou [46] | The last sentence of the paragraph refers to “the general superiority of relational databases over MongoDB.” A benchmark of specific tweet workloads cannot establish a general ranking in either direction. The paragraph opening and closing synthesis already recognize that results depend on workload. | “These results apply to the tested Twitter workloads and configurations [46].” |

Primary sources: [Tao et al., author preprint, §§3–4](https://arxiv.org/html/2409.16544v1), [Ciumac et al., Figure 7, Table 10 and limitations](https://doi.org/10.3390/fi18010057), [Pantelić et al., §3.6](https://doi.org/10.3390/fi18010053), and [Leung and Zhou, publisher record](https://doi.org/10.3233/WEB-160344).

## Checks supported by primary evidence

- The Tao et al. configuration reported in §8.1 supports the roughly 34% optimal-plan selection rate and runtimes over three times those of a collection scan for some tested plans. [Author preprint](https://arxiv.org/html/2409.16544v1)
- Ciumac et al. supports the 62 s versus 85 s bulk-ingestion comparison, the 45 ms versus 310 ms full-text-search comparison, and MongoDB's higher throughput for the tested combinations in Table 8. The methods and throughput table respectively report 50 runs and 35 measured runs, a difference the manuscript flags. [Figures 7 and 9 and Table 8](https://doi.org/10.3390/fi18010057)
- The research notes transcribe the Ferreira et al. [43] Table 2 values as 867.31 to 38.41 operations/s for workload A and 927.10 to 307.78 for B. Recalculation gives drops of 95.6% and 66.8%, respectively. The independent retrieval of Table 2 remains open. [Local source notes](vicky/key_findings/section_6_2.md) · [IEEE](https://doi.org/10.1109/ACCESS.2025.3558923)
- Makris et al. [45] supports the roughly 2.1× average PostgreSQL/PostGIS speedup over the studied 11 queries and MongoDB's faster result for the specific polygon-intersection query Q9. [§§4.5–5 and Figure 11](https://doi.org/10.1007/s10707-020-00407-w)
- The author abstract for Leung and Zhou [46] supports the four database engines and the 1–50 million tweet range. [Publisher record](https://doi.org/10.3233/WEB-160344)
- Hewasinghage et al. [36] supports the RUBiS evaluation and the workload-driven multicriteria method. The Ferreira et al. [56] edge/fog survey supports realistic edge benchmarks and energy measures as research priorities. [Hewasinghage et al.](https://doi.org/10.1007/s10115-023-01828-3) · [Ferreira et al., institutional full text](https://repositorio.inesctec.pt/server/api/core/bitstreams/237b903d-27bf-413a-82e2-0f69113a77cc/content)
- MongoDB's manual confirms that the self-managed sharded-cluster filesystem snapshot procedure coordinates the config server and shards and stops writes and the balancer. Its time-series guidance identifies data that is not time-dependent as unsuitable for time-series collections. [Snapshot procedure](https://www.mongodb.com/docs/manual/tutorial/backup-sharded-cluster-with-filesystem-snapshots/) · [Time Series](https://www.mongodb.com/docs/manual/core/timeseries-collections/)

## Full-text access and evidence limits

- The full text of Leung and Zhou [46] could not be reopened. The single-host VM setup, duplicated tweets, Redis memory limitation, and individual rankings still rely on the team's earlier notes. [Publisher record](https://doi.org/10.3233/WEB-160344)
- The full text of Ferreira et al. [43] could not be reopened. The two stated percentages agree with the team's Table 2 transcription. [IEEE](https://doi.org/10.1109/ACCESS.2025.3558923)
- Jose and Abraham [6] and Bansal et al. [35] are cited for background or method descriptions supported by their author abstracts. The full texts were not available during this pass. For Cabral et al. [23] and Sachdeva et al. [34], the publisher pages did not reopen during this pass. The current descriptions are consistent with the publisher previews recorded in the team notes and cite no precise benchmark results. [Jose and Abraham](https://doi.org/10.1109/NETACT.2017.8076778) · [Bansal et al.](https://link.springer.com/article/10.1007/s11227-023-05613-5) · [Cabral et al.](https://doi.org/10.1016/j.is.2023.102165) · [Sachdeva et al.](https://doi.org/10.1016/j.datak.2024.102360)

Full claim-by-claim sign-off and the formal similarity report remain open.
