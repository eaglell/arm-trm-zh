##### ​0x006C, LDREX_SPEC, Exclusive
operation speculatively executed, Load-Exclusive

##### `0x006C`, LDREX_SPEC, Exclusive operation speculatively executed, Load-Exclusive

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> Load-Exclusive instruction.

The definition of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> is <span class="small">IMPLEMENTATION DEFINED</span> but must be the same as for the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x006F--STREX-SPEC--Exclusive-operation-speculatively-executed--Store-Exclusive?lang=en#event_strex_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x006F--STREX-SPEC--Exclusive-operation-speculatively-executed--Store-Exclusive?lang=en#event_strex_spec">STREX_SPEC</a> event.

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
