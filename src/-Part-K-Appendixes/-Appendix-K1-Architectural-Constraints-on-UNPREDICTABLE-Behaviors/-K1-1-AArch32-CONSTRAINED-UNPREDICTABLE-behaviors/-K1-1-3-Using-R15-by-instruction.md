##### ​K1.1.3 Using R15 by instruction

##### K1.1.3 Using R15 by instruction

All uses of R15 by instruction as a named register specifier for a source register that are described as <span class="small">CONSTRAINED UNPREDICTABLE</span> in the pseudocode or in other places in this Manual must do one of the following:

- Cause the instruction to be treated as <span class="small">UNDEFINED</span>.

- Cause the instruction to execute as a NOP.

- Read the Program Counter with the standard offset that applies for the current instruction set.

- Read the Program Counter with the standard offset that applies for the current instruction set with alignment to a word boundary.

- Read 0. This is Arm preferred behavior.

- Read or return an <span class="small">UNKNOWN</span> value for the source register specified as R15.

All uses of R15 as a named register specifier for a destination register that are described as <span class="small">CONSTRAINED UNPREDICTABLE</span> in the pseudocode or in other places in this Manual must do one of the following:

- Cause the instruction to be treated as <span class="small">UNDEFINED</span>.

- Cause the instruction to execute as a NOP.

- Ignore the write.

- Branch to an <span class="small">UNKNOWN</span> location in either A32 or T32 state.

Instructions that are <span class="small">CONSTRAINED UNPREDICTABLE</span> when the base register is R15 and the instruction specifies a writeback of the base register, are treated as having R15 as both a source register and a destination register.

For instructions that have two destination registers, for example `LDRD`, `MRRC`, and many of the multiply instructions, if Rt, Rt2, RdLo, or RdHi is R15, then the other destination register of the pair is <span class="small">UNKNOWN</span> if the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior for the write to R15 is either to ignore the write or to branch to an <span class="small">UNKNOWN</span> location.

For instructions that affect any or all of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.{N, Z, C, V}, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.Q, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.GE when the register specifier is not R15, any flags affected by an instruction that is <span class="small">CONSTRAINED UNPREDICTABLE</span> when the register specifier is R15 become <span class="small">UNKNOWN</span>.

In addition, for `MRC` instructions that use R15 as the destination register descriptor, and therefore target APSR_nzcv where these are described as being <span class="small">CONSTRAINED UNPREDICTABLE</span>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.{N, Z, C, V} becomes <span class="small">UNKNOWN</span>.
