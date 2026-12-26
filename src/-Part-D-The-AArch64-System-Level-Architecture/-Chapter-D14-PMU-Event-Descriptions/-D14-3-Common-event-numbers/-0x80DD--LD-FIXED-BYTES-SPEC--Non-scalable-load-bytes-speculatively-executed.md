##### ​0x80DD,
LD_FIXED_BYTES_SPEC, Non-scalable load bytes speculatively
executed

##### `0x80DD`, LD_FIXED_BYTES_SPEC, Non-scalable load bytes speculatively executed

The counter counts each speculatively read byte counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80DB--LDST-FIXED-BYTES-SPEC--Non-scalable-load-and-store-bytes-speculatively-executed?lang=en#event_ldst_fixed_bytes_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80DB--LDST-FIXED-BYTES-SPEC--Non-scalable-load-and-store-bytes-speculatively-executed?lang=en#event_ldst_fixed_bytes_spec">LDST_FIXED_BYTES_SPEC</a>.

For each instruction, the counter is incremented by the number of bytes transferred per register multiplied by the number of registers transferred. That is, the counter is incremented by:

- Half the value that the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80DB--LDST-FIXED-BYTES-SPEC--Non-scalable-load-and-store-bytes-speculatively-executed?lang=en#event_ldst_fixed_bytes_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80DB--LDST-FIXED-BYTES-SPEC--Non-scalable-load-and-store-bytes-speculatively-executed?lang=en#event_ldst_fixed_bytes_spec">LDST_FIXED_BYTES_SPEC</a> event counts if the operation is a load atomic, compare and swap, or swap operation.
- The same as for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80DB--LDST-FIXED-BYTES-SPEC--Non-scalable-load-and-store-bytes-speculatively-executed?lang=en#event_ldst_fixed_bytes_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x80DB--LDST-FIXED-BYTES-SPEC--Non-scalable-load-and-store-bytes-speculatively-executed?lang=en#event_ldst_fixed_bytes_spec">LDST_FIXED_BYTES_SPEC</a> if the operation is any other load operation.
