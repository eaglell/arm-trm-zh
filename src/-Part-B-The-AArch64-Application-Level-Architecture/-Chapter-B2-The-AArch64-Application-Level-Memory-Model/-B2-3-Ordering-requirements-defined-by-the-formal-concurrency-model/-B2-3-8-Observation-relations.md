##### ​B2.3.8 Observation relations

##### B2.3.8 Observation relations

Explicit-Observed-by  
An Effect E<sub>1</sub> is *Explicit-Observed-by* an Effect E<sub>2</sub> if one of the following applies:

- All of the following apply:

  - E<sub>1</sub> is an Explicit Memory Effect.

  - E<sub>2</sub> Reads-from-memory E<sub>1</sub>.

  - E<sub>1</sub> and E<sub>2</sub> are from different Processing Elements.

  - E<sub>2</sub> is an Explicit Memory Effect.

- All of the following apply:

  - E<sub>1</sub> is an Explicit Memory Effect.

  - E<sub>1</sub> is Coherence-before E<sub>2</sub>.

  - E<sub>1</sub> and E<sub>2</sub> are from different Processing Elements.

  - E<sub>2</sub> is an Explicit Memory Effect.

Tag-Observed-by  
An Effect E<sub>1</sub> is *Tag-Observed-by* an Effect E<sub>2</sub> if one of the following applies:

- All of the following apply:

  - E<sub>1</sub> is an Explicit Memory Write Effect.

  - E<sub>2</sub> Reads-from-memory E<sub>1</sub>.

  - E<sub>1</sub> and E<sub>2</sub> are from different Processing Elements.

  - E<sub>2</sub> is an Implicit Tag Memory Read Effect.

- All of the following apply:

  - E<sub>1</sub> is an Implicit Tag Memory Read Effect.

  - E<sub>1</sub> is Coherence-before E<sub>2</sub>.

  - E<sub>1</sub> and E<sub>2</sub> are from different Processing Elements.

  - E<sub>2</sub> is an Explicit Memory Write Effect.

TLBUncacheable-coherence-before  
An Effect E<sub>1</sub> is *TLBUncacheable-coherence-before* an Effect E<sub>2</sub> if all of the following apply:

- E<sub>1</sub> is an Implicit TTD Memory Read Effect.

- E<sub>1</sub> is Translation-intrinsically-before E<sub>3</sub>.

- E<sub>3</sub> is a TLBUncacheable Fault Effect.

- E<sub>1</sub> is Coherence-before E<sub>2</sub>.

- One of the following applies:

  - E<sub>2</sub> is an Explicit Memory Write Effect.

  - E<sub>2</sub> is an Implicit TTD Memory Write Effect.

Hardware-Update-coherence-before  
An Effect E<sub>1</sub> is *Hardware-Update-coherence-before* an Effect E<sub>2</sub> if all of the following apply:

- E<sub>1</sub> is an Explicit Memory Read Effect.

- E<sub>1</sub> is Coherence-before E<sub>2</sub>.

- E<sub>2</sub> is an Implicit TTD Memory Write Effect.

<span id="tlbi_coherence_before">TLBI-coherence-before</span>  
An Effect E<sub>1</sub> is *TLBI-coherence-before* an Effect E<sub>2</sub> if all of the following apply:

- E<sub>1</sub> is a TLBI Effect.

- E<sub>1</sub> is TLBI-before E<sub>3</sub>.

- E<sub>3</sub> is an Implicit TTD Memory Read Effect.

- E<sub>3</sub> is Coherence-before E<sub>2</sub>.

- E<sub>2</sub> is a Memory Write Effect.

TTD-Observed-by  
An Effect E<sub>1</sub> is *TTD-Observed-by* an Effect E<sub>2</sub> if one of the following applies:

- All of the following apply:

  - E<sub>1</sub> is an Implicit TTD Memory Effect.

  - E<sub>2</sub> Reads-from-memory E<sub>1</sub>.

- All of the following apply:

  - E<sub>2</sub> Reads-from-memory E<sub>1</sub>.

  - E<sub>2</sub> is an Implicit TTD Memory Effect.

- E<sub>1</sub> is TLBUncacheable-coherence-before E<sub>2</sub>.

- E<sub>1</sub> is Hardware-Update-coherence-before E<sub>2</sub>.

- All of the following apply:

  - E<sub>1</sub> is an Implicit TTD Memory Write Effect.

  - E<sub>1</sub> is Coherence-before E<sub>2</sub>.

  - E<sub>2</sub> is a Memory Write Effect.

- All of the following apply:

  - E<sub>1</sub> is a Memory Write Effect.

  - E<sub>1</sub> is Coherence-before E<sub>2</sub>.

  - E<sub>2</sub> is an Implicit TTD Memory Write Effect.

- E<sub>1</sub> is TLBI-coherence-before E<sub>2</sub>.

IC-Coherence-before  
An Effect E<sub>1</sub> is *IC-coherence-before* an Effect E<sub>2</sub> if one of the following applies:

- All of the following apply:

  - The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC is 0.

  - The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.IDC is 0.

  - E<sub>1</sub> is an IC Effect.

  - E<sub>1</sub> is IC-before E<sub>3</sub>.

  - E<sub>3</sub> is an Implicit Instruction Memory Read Effect.

  - E<sub>3</sub> is Coherence-before E<sub>4</sub>.

  - E<sub>4</sub> is a Memory Write Effect.

  - E<sub>4</sub> is DC-before E<sub>2</sub>.

  - E<sub>2</sub> is a DC CVAU Effect.

- All of the following apply:

  - The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC is 0.

  - The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.IDC is 1.

  - E<sub>1</sub> is an IC Effect.

  - E<sub>1</sub> is IC-before E<sub>3</sub>.

  - E<sub>3</sub> is an Implicit Instruction Memory Read Effect.

  - E<sub>3</sub> is Coherence-before E<sub>2</sub>.

  - E<sub>2</sub> is a Memory Write Effect.

- All of the following apply:

  - The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC is 1.

  - The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.IDC is 1.

  - E<sub>1</sub> is an Implicit Instruction Memory Read Effect.

  - E<sub>1</sub> is Coherence-before E<sub>2</sub>.

  - E<sub>2</sub> is a Memory Write Effect.

Instruction-Observed-by  
An Effect E<sub>1</sub> is *Instruction-Observed-by* an Effect E<sub>2</sub> if one of the following applies:

- All of the following apply:

  - E<sub>2</sub> Reads-from-memory E<sub>1</sub>.

  - E<sub>2</sub> is an Implicit Instruction Memory Read Effect.

- E<sub>1</sub> is IC-before E<sub>2</sub>.

- All of the following apply:

  - E<sub>1</sub> is a DC CVAU Effect.

  - E<sub>1</sub> is DC-before E<sub>2</sub>.

  - E<sub>2</sub> is a Memory Write Effect.

- All of the following apply:

  - E<sub>1</sub> is a Memory Write Effect.

  - E<sub>1</sub> is DC-before E<sub>2</sub>.

  - E<sub>2</sub> is a DC CVAU Effect.

- E<sub>1</sub> is IC-coherence-before E<sub>2</sub>.

Observed-by  
An Effect E<sub>1</sub> is *Observed-by* an Effect E<sub>2</sub> if one of the following applies:

- E<sub>1</sub> is Explicit-Observed-by either E<sub>2</sub> or an Effect which belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

- E<sub>1</sub> is Tag-Observed-by either E<sub>2</sub> or an Effect which belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

- E<sub>1</sub> is TTD-Observed-by E<sub>2</sub>.

- E<sub>1</sub> is Instruction-Observed-by E<sub>2</sub>.
