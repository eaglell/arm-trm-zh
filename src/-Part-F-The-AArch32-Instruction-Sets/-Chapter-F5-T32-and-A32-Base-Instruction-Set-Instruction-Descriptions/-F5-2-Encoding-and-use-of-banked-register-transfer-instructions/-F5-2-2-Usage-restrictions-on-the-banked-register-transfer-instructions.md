##### ​F5.2.2 Usage restrictions on the banked
register transfer instructions

##### F5.2.2 Usage restrictions on the banked register transfer instructions

`MRS` (banked register) and `MSR` (banked register) instructions are <span class="small">CONSTRAINED UNPREDICTABLE</span> if any of the following applies:

- The instruction is executed in User mode.

- The instruction accesses a banked register that is not implemented, or that either:

  - Is not accessible from the current Privilege level and Security state.

  - Can be accessed from the current mode by using a different instruction.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-33-CONSTRAINED-UNPREDICTABLE-behavior-of-EL2-features?lang=en#cegfjhcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-33-CONSTRAINED-UNPREDICTABLE-behavior-of-EL2-features?lang=en#cegfjhcd">MSR (banked register) and MRS (banked register)</a> describes the permitted <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior.

An `MRS` (banked register) instruction or an `MSR` (banked register) instruction executed:

- At Non-secure EL1 cannot access any Hyp mode banked registers.

- At Non-secure EL1 or EL2 cannot access any Monitor mode banked registers.

- In a Secure mode other than Monitor mode cannot access any Hyp banked registers.

This means that the banked registers that `MRS` (banked register) and `MSR` (banked register) instructions cannot access are:

From Monitor mode  
- The current mode registers R8_usr-R12_usr, SP_mon, LR_mon, and SPSR_mon.

From Hyp mode  
- The Monitor mode registers SP_mon, LR_mon, and SPSR_mon.

- The current mode registers R8_usr-R12_usr, SP_hyp, LR_usr, and SPSR_hyp.

> #### Note
>
> `MRS` (banked register) and `MSR` (banked register) instructions can access the current mode register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf">ELR_hyp</a>.

From FIQ mode  
- From Non-secure EL1, the Monitor mode registers SP_mon, LR_mon, and SPSR_mon.

- The Hyp mode registers SP_hyp, SPSR_hyp, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf">ELR_hyp</a>.

- The current mode registers R8_fiq-R12_fiq, SP_fiq, LR_fiq, and SPSR_fiq.

From System mode  
- From Non-secure EL1, the Monitor mode registers SP_mon, LR_mon, and SPSR_mon.

- The Hyp mode registers SP_hyp, SPSR_hyp, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf">ELR_hyp</a>.

- The current mode registers R8_usr-R12_usr, SP_usr, and LR_usr.

From Supervisor mode, Abort mode, Undefined mode, and IRQ mode  
- From Non-secure EL1, the Monitor mode registers SP_mon, LR_mon, and SPSR_mon.

- The Hyp mode registers SP_hyp, SPSR_hyp, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-10-AArch32-general-purpose-registers--the-PC--and-the-Special-purpose-registers/-G1-10-3-ELR-hyp?lang=en#beijhfcf">ELR_hyp</a>.

- The current mode registers R8_usr-R12_usr, SP\_\<current_mode\>, LR\_\<current_mode\>, and SPSR\_\<current_mode\>.

If EL3 is using AArch64, all `MRS` (banked register) and `MSR` (banked register) accesses to the Monitor mode registers from Secure EL1 modes are trapped to EL3.

For more information, see:

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-2-Encoding-and-use-of-banked-register-transfer-instructions/-F5-2-3-Encoding-the-register-argument-in-the-banked-register-transfer-instructions?lang=en#chdfedbb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-2-Encoding-and-use-of-banked-register-transfer-instructions/-F5-2-3-Encoding-the-register-argument-in-the-banked-register-transfer-instructions?lang=en#chdfedbb">Encoding the register argument in the banked register transfer instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-2-Encoding-and-use-of-banked-register-transfer-instructions/-F5-2-4-Pseudocode-support-for-the-banked-register-transfer-instructions?lang=en#babgeedd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-2-Encoding-and-use-of-banked-register-transfer-instructions/-F5-2-4-Pseudocode-support-for-the-banked-register-transfer-instructions?lang=en#babgeedd">Pseudocode support for the banked register transfer instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-119-MRS--Banked-register-?lang=en#isa_mrs_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-119-MRS--Banked-register-?lang=en#isa_mrs_br">MRS (Banked register)</a>.

- <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-120-MSR--Banked-register-?lang=en#isa_msr_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-120-MSR--Banked-register-?lang=en#isa_msr_br">MSR (Banked register)</a>.

> #### Note
>
> <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior must not give access to registers that are not accessible from the current Privilege level and Security state.
