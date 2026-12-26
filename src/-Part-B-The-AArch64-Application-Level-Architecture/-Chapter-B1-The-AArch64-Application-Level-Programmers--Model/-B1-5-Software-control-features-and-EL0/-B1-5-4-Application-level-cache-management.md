##### ​B1.5.4 Application level cache
management

##### B1.5.4 Application level cache management

A small number of cache maintenance instructions can be enabled at EL0 from higher levels of privilege using the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a> System register. Any access from EL0 to an operation without access permission causes the instruction to be trapped.

About the available operations, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-3-Application-level-access-to-functionality-related-to-caches?lang=en#chdgbcai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-7-Caches-and-memory-hierarchy/-B2-7-3-Application-level-access-to-functionality-related-to-caches?lang=en#chdgbcai">Application level access to functionality related to caches</a>.
