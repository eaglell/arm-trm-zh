#### ​G4.6 External aborts

#### G4.6 External aborts

The Arm architecture defines External aborts as errors that occur in the memory system, other than those that are detected by the MMU or Debug hardware. An External abort might signal a data corruption to the PE. For example, a memory location might have been corrupted, and this corruption is detected by hardware using a parity or error correction code (ECC). The error might have been propagated.

The RAS Extension provides mechanisms for software to determine the extent of the corruption and contain propagation of the error. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture?lang=en#ras_pe_architecture" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture?lang=en#ras_pe_architecture">RAS PE Architecture</a>.

An External abort is one of:

- Synchronous.

- Precise asynchronous.

- Imprecise asynchronous.

For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-3-Exception-terminology?lang=en#g1beihgdhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-3-Exception-terminology?lang=en#g1beihgdhd">Exception terminology</a>.

The RAS Extension provides an expanded taxonomy for describing aborts. When the RAS Extension is not implemented, the Arm architecture does not provide any method to distinguish between precise asynchronous and imprecise asynchronous External aborts.

VMSAv8-32 permits External aborts on data accesses, translation table walks, and instruction fetches to be either synchronous or asynchronous. The reported fault code identifies whether the External abort is synchronous or asynchronous.

It is <span class="small">IMPLEMENTATION DEFINED</span> which External aborts, if any, are supported. Asynchronous External aborts generate SError exceptions.

In AArch32 state:

- SError exceptions are taken as asynchronous Data Abort exceptions.

- Synchronous External aborts:

  - On data accesses are taken as synchronous Data Abort exceptions.

  - On instruction fetches, or prefetches, are taken as synchronous Prefetch Abort exceptions.

See also:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts/-G5-11-5-External-abort-on-a-translation-table-walk?lang=en#chdbdhah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-11-VMSAv8-32-memory-aborts/-G5-11-5-External-abort-on-a-translation-table-walk?lang=en#chdbdhah">External abort on a translation table walk</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32?lang=en#cihgiebj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-13-Handling-exceptions-that-are-taken-to-an-Exception-level-using-AArch32?lang=en#cihgiebj">Handling exceptions that are taken to an Exception level using AArch32</a>.

Normally, External aborts are rare. An imprecise asynchronous External abort is likely to be fatal to the process that is running. Arm recommends that implementations make External aborts precise wherever possible.

The following subsections give more information about possible External aborts:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-6-External-aborts/-G4-6-1-Provision-for-classification-of-External-aborts?lang=en#beihfhff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-6-External-aborts/-G4-6-1-Provision-for-classification-of-External-aborts?lang=en#beihfhff">Provision for classification of External aborts</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-6-External-aborts/-G4-6-2-Parity-or-ECC-error-reporting--FEAT-RAS-not-implemented?lang=en#beicahad" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-6-External-aborts/-G4-6-2-Parity-or-ECC-error-reporting--FEAT-RAS-not-implemented?lang=en#beicahad">Parity or ECC error reporting, FEAT_RAS not implemented</a>.

The section <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation?lang=en#chdiaafi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-12-Exception-reporting-in-a-VMSAv8-32-implementation?lang=en#chdiaafi">Exception reporting in a VMSAv8-32 implementation</a> describes the reporting of External aborts.
