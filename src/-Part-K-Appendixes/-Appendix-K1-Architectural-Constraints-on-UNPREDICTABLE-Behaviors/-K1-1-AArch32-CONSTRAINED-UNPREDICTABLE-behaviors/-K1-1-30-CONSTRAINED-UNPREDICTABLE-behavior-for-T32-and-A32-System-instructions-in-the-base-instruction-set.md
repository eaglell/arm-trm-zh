##### ​K1.1.30 CONSTRAINED
UNPREDICTABLE behavior for T32 and A32 System instructions in
the base instruction set

##### K1.1.30 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior for T32 and A32 System instructions in the base instruction set

This section lists the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior for the different T32 and A32 System instructions.

> #### Note
>
> If an instruction can result in <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior that is not specific to that particular instruction, see the relevant section in this appendix for a description of the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior.

###### K1.1.30.1 SRS (T32)

For a description of this instruction and the encoding, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs">SRS, SRSDA, SRSDB, SRSIA, SRSIB</a>.

**K1.1.30.1.1 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior**

For all encodings:

- If the instruction specifies an illegal mode field, then one of the following behaviors must occur:

  - The instruction is <span class="small">UNDEFINED</span>.

  - The instruction executes as a NOP.

  - R13 of the current mode is used.

  - The store occurs to an <span class="small">UNKNOWN</span> address, and if the instruction specifies writeback, any general-purpose register that can be accessed without privilege violation from the current Exception level become <span class="small">UNKNOWN</span>.

###### K1.1.30.2 SRS (A32)

For a description of this instruction and the encoding, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-210-SRS--SRSDA--SRSDB--SRSIA--SRSIB?lang=en#isa_srs">SRS, SRSDA, SRSDB, SRSIA, SRSIB</a>.

**K1.1.30.2.1 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior**

For all encodings:

- If the instruction specifies an illegal mode field, then one of the following behaviors must occur:

  - The instruction is <span class="small">UNDEFINED</span>.

  - The instruction executes as a NOP.

  - R13 of the current mode is used.

  - The store occurs to an <span class="small">UNKNOWN</span> address, and if the instruction specifies writeback, any general-purpose register that can be accessed without privilege violation from the current Exception level become <span class="small">UNKNOWN</span>.

###### K1.1.30.3 SUBS PC, LR and related instructions (T32)

For a description of this instruction and the encoding, see the exception return form of <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i">SUB, SUBS (immediate)</a>.

**K1.1.30.3.1 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior**

For all encodings:

- If this instruction is executed in User mode or in System mode, then one of the following behaviors must occur:

  - The instruction is <span class="small">UNDEFINED</span>.

  - The instruction executes as a NOP.

- If the instruction transfers an illegal mode encoding to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.M, then this invokes the illegal exception return.

  > #### Note
  >
  > An illegal mode encoding is either an unallocated mode encoding or one that is not accessible at the current Exception level.

For encoding T5:

- If `hw1`\[3:0\] are not `0b1110`, and the instruction is executed when not in Hyp mode, System mode, or User mode, then one of the following behaviors must occur:

  - The instruction is <span class="small">UNDEFINED</span>.

  - The instruction is treated as a NOP.

  - The instruction is treated as if `hw1`\[3:0\] are `0b1110`.

  - The Program Counter is set using the value in the register specified by `hw1`\[3:0\].

###### K1.1.30.4 SUBS PC. LR and related instructions (A32)

For a description of this instruction and the encoding, see the exception return forms of <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r">MOV, MOVS (register)</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-246-SUB--SUBS--immediate-?lang=en#isa_sub_i">SUB, SUBS (immediate)</a>.

**K1.1.30.4.1 <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior**

For all encodings:

- If this instruction is executed in User mode or in System mode, then one of the following behaviors must occur:

  - The instruction is <span class="small">UNDEFINED</span>.

  - The instruction executes as a NOP.

- If the instruction transfers an illegal mode encoding to <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.M, then this invokes the illegal exception return.

  > #### Note
  >
  > An illegal mode encoding is either an unallocated mode encoding or one that is not accessible at the current Exception level.
