##### ​0x007D, DSB_SPEC, Barrier
speculatively executed, DSB

##### `0x007D`, DSB_SPEC, Barrier speculatively executed, DSB

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> data synchronization and speculative load barrier instruction.

This includes the `CP15DSB`, `SSBB`, and `PSSBB` instructions.

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
