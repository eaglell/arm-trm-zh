##### ​0x007E, DMB_SPEC, Barrier
speculatively executed, DMB

##### `0x007E`, DMB_SPEC, Barrier speculatively executed, DMB

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> data memory barrier instruction.

This includes the `CP15DSB` instruction.

This does not include the implied barrier operations of load/store operations with release consistency semantics.

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
