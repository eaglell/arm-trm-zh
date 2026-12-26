##### ​D17.6.5 Additional information for each
profiled conditional instruction

##### D17.6.5 Additional information for each profiled conditional instruction

For an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbaecdig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbaecdig">Architecturally executed</a> sampled conditional operation that finishes execution, the profiling operation records:

- That the sampled operation was conditional.

- Whether the condition passed or failed.

Only operations where the conditionality is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{N, Z, C, V} are treated as conditional operations. Predicated SVE and SME operations are not treated as conditional operations, because the conditionality of the operation is controlled by a predicate

For each of the following operations, it is <span class="small">IMPLEMENTATION DEFINED</span> whether it is treated as a conditional operation:

- Conditional select, both integer and floating-point.

- Conditional select increment.

- Conditional select negation.

- Conditional select inversion.

- Conditional compare, both integer and floating-point.

- Conditional compare negative.

Arm recommends that all operations where the conditionality is controlled by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{N, Z, C, V} are treated as conditional operations.

Micro-ops might have different characteristics from the architectural instructions they are created from. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-2-Information-collected-for-micro-ops?lang=en#babdcifjd6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-2-Information-collected-for-micro-ops?lang=en#babdcifjd6">Information collected for micro-ops</a> for more information.

> #### Note
>
> If the implementation samples architectural instructions, for some alias instructions, the alias specifies the opposite condition to the machine instruction that they alias. For example, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-139-CSET?lang=en#isa_cset_csinc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-139-CSET?lang=en#isa_cset_csinc">CSET</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-140-CSETM?lang=en#isa_csetm_csinv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-140-CSETM?lang=en#isa_csetm_csinv">CSETM</a>. The event as captured by SPE always captures the result of the machine instruction, not the alias.

For conditional branches, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-3-Additional-information-for-each-profiled-branch-or-exception-return?lang=en#babjjibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D17-The-Statistical-Profiling-Extension/-D17-6-The-profiling-data/-D17-6-3-Additional-information-for-each-profiled-branch-or-exception-return?lang=en#babjjibd">Additional information for each profiled branch or exception return</a>.
