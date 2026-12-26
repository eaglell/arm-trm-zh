##### ​C3.2.3 Load/store pair

##### C3.2.3 Load/store pair

The load/store pair instructions support the following addressing modes:

- Base plus a scaled 7-bit signed immediate offset.

- Pre-indexed by a scaled 7-bit signed immediate offset.

- Post-indexed by a scaled 7-bit signed immediate offset.

See also <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/store addressing modes</a>.

If a Load Pair instruction specifies the same register for the two registers that are being loaded, then behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span> and one of the following behaviors must occur:

- The instruction is treated as <span class="small">UNDEFINED</span>.

- The instruction is treated as a `NOP`.

- The instruction performs all the loads using the specified addressing mode and the register that is loaded takes an <span class="small">UNKNOWN</span> value.

If a Load Pair instruction specifies writeback and one of the registers being loaded is also the base register, then behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span> and one of the following behaviors must occur:

- The instruction is treated as <span class="small">UNDEFINED</span>.

- The instruction is treated as a `NOP`.

- The instruction performs all of the loads using the specified addressing mode, and the base register becomes <span class="small">UNKNOWN</span>. In addition, if an exception occurs during the instruction, the base address might be corrupted so that the instruction cannot be repeated.

If a Store Pair instruction performs a writeback and one of the registers being stored is also the base register, then behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span> and one of the following behaviors must occur:

- The instruction is treated as <span class="small">UNDEFINED</span>.

- The instruction is treated as a `NOP`.

- The instruction performs all the stores of the registers indicated by the specified addressing mode, but the value stored for the base register is <span class="small">UNKNOWN</span>.

<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-3-Load-store-pair?lang=en#tbl_chdcffeb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-3-Load-store-pair?lang=en#tbl_chdcffeb">Table C3-22</a> shows the load/store pair instructions.

<div>

| Mnemonic | Instruction                        | See                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|----------|------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `LDP`    | Load pair of registers             | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-216-LDP?lang=en#isa_ldp_gen" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-216-LDP?lang=en#isa_ldp_gen">LDP</a>   |
| `LDPSW`  | Load pair of registers signed word | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-217-LDPSW?lang=en#isa_ldpsw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-217-LDPSW?lang=en#isa_ldpsw">LDPSW</a> |
| `STP`    | Store pair of registers            | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-419-STP?lang=en#isa_stp_gen" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-419-STP?lang=en#isa_stp_gen">STP</a>   |

Table C3-22 Load/store pair instructions

</div>
