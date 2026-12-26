##### ​0x809E,
SVE_ST_CONTIG_SPEC, Operation speculatively executed, SVE contiguous
store element

##### `0x809E`, SVE_ST_CONTIG_SPEC, Operation speculatively executed, SVE contiguous store element

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> operation that writes to memory counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x809C--SVE-LDST-CONTIG-SPEC--Operation-speculatively-executed--SVE-contiguous-load--store--or-prefetch-element?lang=en#event_sve_ldst_contig_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x809C--SVE-LDST-CONTIG-SPEC--Operation-speculatively-executed--SVE-contiguous-load--store--or-prefetch-element?lang=en#event_sve_ldst_contig_spec">SVE_LDST_CONTIG_SPEC</a> due to any of:

- A predicated single vector contiguous store instruction operating on the SVE registers.

When FEAT_SME is implemented, this includes the following instructions:

- SME: `ST1B`, `ST1D`, `ST1H`, `ST1Q`, `ST1W`, `STNT1B`, `STNT1D`, `STNT1H`, and `STNT1Q`.
