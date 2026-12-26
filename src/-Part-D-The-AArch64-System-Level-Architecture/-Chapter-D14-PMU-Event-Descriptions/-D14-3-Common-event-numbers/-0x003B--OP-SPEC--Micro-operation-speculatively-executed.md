##### ​0x003B, OP_SPEC, Micro-operation
speculatively executed

##### `0x003B`, OP_SPEC, Micro-operation speculatively executed

The counter counts each operation <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> by the PE.

This includes operations that would not be executed in a Simple sequential execution of the program.

PMCEID1_EL0\[27\] reads as 1 if this event is implemented and 0 otherwise.
