#### ​G5.10 Caches in VMSAv8-32

#### G5.10 Caches in VMSAv8-32

The Arm architecture describes the required behavior of an implementation of the architecture. As far as possible it does not restrict the implemented microarchitecture, or the implementation techniques that might achieve the required behavior.

Maintaining this level of abstraction is difficult when describing the relationship between memory address translation and caches, especially regarding the indexing and tagging policy of caches. This section:

- Summarizes the architectural requirements for the interaction between caches and memory translation.

- Gives some information about the likely implementation impact of the required behavior.

The following sections give this information:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-1-Data-and-unified-caches?lang=en#beijdbfj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-1-Data-and-unified-caches?lang=en#beijdbfj">Data and unified caches</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beiiaaih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-2-Instruction-caches?lang=en#beiiaaih">Instruction caches</a>.

In addition <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-3-Cache-maintenance-requirement-created-by-changing-translation-table-attributes?lang=en#beibacbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-10-Caches-in-VMSAv8-32/-G5-10-3-Cache-maintenance-requirement-created-by-changing-translation-table-attributes?lang=en#beibacbi">Cache maintenance requirement created by changing translation table attributes</a> describes the cache maintenance required after updating the translation tables to change the attributes of an area of memory.

For more information about cache maintenance see:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support?lang=en#beicgbje" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support?lang=en#beicgbje">AArch32 cache and branch predictor support</a>. This section describes the Arm cache maintenance instructions.

- <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions/-K14-5-9-Cache-maintenance-System-instructions?lang=en#register_functional_index_aarch32_cache_maintenance" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions/-K14-5-9-Cache-maintenance-System-instructions?lang=en#register_functional_index_aarch32_cache_maintenance">Cache maintenance System instructions</a>. This section summarizes the System register encodings used for these operations when executing in AArch32 state.
