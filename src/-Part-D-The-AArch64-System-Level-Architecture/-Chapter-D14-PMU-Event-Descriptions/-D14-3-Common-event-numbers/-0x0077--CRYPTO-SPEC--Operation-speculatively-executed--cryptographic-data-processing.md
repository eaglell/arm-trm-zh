##### ​0x0077, CRYPTO_SPEC, Operation
speculatively executed, cryptographic data processing

##### `0x0077`, CRYPTO_SPEC, Operation speculatively executed, cryptographic data processing

The counter counts each operation counted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x001B--INST-SPEC--Operation-speculatively-executed?lang=en#event_inst_spec" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-3-Common-event-numbers/-0x001B--INST-SPEC--Operation-speculatively-executed?lang=en#event_inst_spec">INST_SPEC</a> that is a cryptographic operation.

Operations due to the following instructions are counted as cryptographic data-processing operations:

- In AArch64 state, instructions from the following sections:
  - <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-31-The-Cryptographic-Extension-in-AArch64-state?lang=en#aa64_crypto_extension" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-8-Data-processing---SIMD-and-floating-point/-C3-8-31-The-Cryptographic-Extension-in-AArch64-state?lang=en#aa64_crypto_extension">The Cryptographic Extension in AArch64 state</a> other than the Advanced SIMD `PMULL` and `PMULL2` (1Q variants) instructions.
  - If FEAT_SVE2 is implemented, SVE2 Crypto Extensions other than the SVE `PMULLB` and `PMULLT` (Q variants) instructions.
- In AArch32 state, instructions from <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-11-The-Cryptographic-Extension-in-AArch32-state?lang=en#aa32_crypto_extension" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-13-Advanced-SIMD-data-processing-instructions/-F2-13-11-The-Cryptographic-Extension-in-AArch32-state?lang=en#aa32_crypto_extension">The Cryptographic Extension in AArch32 state</a> other than `VMULL` (P64 variant).

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
