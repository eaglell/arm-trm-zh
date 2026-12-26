##### ​F1.3.2 Pseudocode description of
conditional execution

##### F1.3.2 Pseudocode description of conditional execution

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-166-CurrentCond?lang=en#asl_func_currentcond_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-166-CurrentCond?lang=en#asl_func_currentcond_0"><code>CurrentCond</code></a>`()` function returns a 4-bit condition specifier as follows:

- For A32 instructions, it returns bits\[31:28\] of the instruction.

- For the T1 and T3 encodings of the Branch instruction (see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-18-B?lang=en#isa_b" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-18-B?lang=en#isa_b">B</a>), it returns the 4-bit `cond` field of the encoding.

- For all other T32 instructions:

  - If `PSTATE.IT<3:0> != '0000'` it returns `PSTATE.IT<7:4>`.

  - If `PSTATE.IT<7:0> == '00000000'` it returns `'1110'`.

  - Otherwise, execution of the instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>.

  For more information, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cegjcbch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cegjcbch">Process state, PSTATE</a>.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-165-ConditionPassed?lang=en#asl_func_conditionpassed_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-3-Pseudocode-for-AArch32-operation/-J1-3-165-ConditionPassed?lang=en#asl_func_conditionpassed_0"><code>ConditionPassed</code></a>`()` function uses this condition specifier and the Condition flags to determine whether the instruction must be executed, by calling the <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-611-ConditionHolds?lang=en#asl_func_conditionholds_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-611-ConditionHolds?lang=en#asl_func_conditionholds_1"><code>ConditionHolds</code></a>`()` function.

<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode">A-profile Architecture Pseudocode</a> includes the definitions of these functions.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-17-AArch32-state-exception-descriptions/-G1-17-1-Undefined-Instruction-exception?lang=en#cihcdfgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-17-AArch32-state-exception-descriptions/-G1-17-1-Undefined-Instruction-exception?lang=en#cihcdfgc">Undefined Instruction exception</a> describes the handling of conditional instructions that are <span class="small">UNDEFINED</span>, <span class="small">UNPREDICTABLE</span>, or <span class="small">CONSTRAINED UNPREDICTABLE</span>. The pseudocode in the Manual, as a sequential description of the instructions, has limitations in this respect. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-1-Format-of-instruction-descriptions/-F1-1-5-Pseudocode-describing-how-the-instruction-operates?lang=en#ciaghejg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-1-Format-of-instruction-descriptions/-F1-1-5-Pseudocode-describing-how-the-instruction-operates?lang=en#ciaghejg">Limitations of the instruction pseudocode</a>.
