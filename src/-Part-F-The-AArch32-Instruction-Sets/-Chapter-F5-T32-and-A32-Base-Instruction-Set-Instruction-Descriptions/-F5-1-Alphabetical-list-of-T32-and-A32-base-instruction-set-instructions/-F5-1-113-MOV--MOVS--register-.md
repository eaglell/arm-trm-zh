##### ​F5.1.113 MOV, MOVS (register)

##### F5.1.113 MOV, MOVS (register)

Move (register) copies a value from a register to the destination register.

If the destination register is not the PC, the MOVS variant of the instruction updates the condition flags based on the result.

The field descriptions for `<Rd>` identify the encodings where the PC is permitted as the destination register. If the destination register is the PC:

- The MOV variant of the instruction is a branch. In the T32 instruction set (encoding T1) this is a simple branch, and in the A32 instruction set it is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- The MOVS variant of the instruction performs an exception return without the use of the stack. In this case:
  - The PE branches to the address written to the PC, and restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>.
  - The PE checks SPSR\_\<current_mode\> for an illegal return event. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-15-Exception-return-to-an-Exception-level-using-AArch32/-G1-15-3-Illegal-return-events-from-AArch32-state?lang=en#chdddjdb">Illegal return events from AArch32 state</a>.
  - The instruction is <span class="small">UNDEFINED</span> in Hyp mode.
  - The instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span> in User mode and System mode.

This instruction is used by the aliases <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-16-ASRS--immediate-?lang=en#isa_asrs_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-16-ASRS--immediate-?lang=en#isa_asrs_mov_r">ASRS (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-14-ASR--immediate-?lang=en#isa_asr_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-14-ASR--immediate-?lang=en#isa_asr_mov_r">ASR (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-102-LSLS--immediate-?lang=en#isa_lsls_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-102-LSLS--immediate-?lang=en#isa_lsls_mov_r">LSLS (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-100-LSL--immediate-?lang=en#isa_lsl_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-100-LSL--immediate-?lang=en#isa_lsl_mov_r">LSL (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-106-LSRS--immediate-?lang=en#isa_lsrs_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-106-LSRS--immediate-?lang=en#isa_lsrs_mov_r">LSRS (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-104-LSR--immediate-?lang=en#isa_lsr_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-104-LSR--immediate-?lang=en#isa_lsr_mov_r">LSR (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-163-RORS--immediate-?lang=en#isa_rors_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-163-RORS--immediate-?lang=en#isa_rors_mov_r">RORS (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-161-ROR--immediate-?lang=en#isa_ror_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-161-ROR--immediate-?lang=en#isa_ror_mov_r">ROR (immediate)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-166-RRXS?lang=en#isa_rrxs_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-166-RRXS?lang=en#isa_rrxs_mov_r">RRXS</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-165-RRX?lang=en#isa_rrx_mov_r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-165-RRX?lang=en#isa_rrx_mov_r">RRX</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r_iclass_t2">T2</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-113-MOV--MOVS--register-?lang=en#isa_mov_r_iclass_t3">T3</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8d4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8d4" />

</div>

###### Encoding for the MOV, rotate right with extend variant

Applies when `(S == '0' && imm5 == '00000' && stype == '11')`

<div>

    MOV{<c>}{<q>}  <Rd>, <Rm>, RRX

</div>

###### Encoding for the MOV, shift or rotate by value variant

Applies when `(S == '0' && !(imm5 == '00000' && stype == '11'))`

<div>

    MOV{<c>}{<q>}  <Rd>, <Rm> {, <shift> #<amount>}

</div>

###### Encoding for the MOVS, rotate right with extend variant

Applies when `(S == '1' && imm5 == '00000' && stype == '11')`

<div>

    MOVS{<c>}{<q>}  <Rd>, <Rm>, RRX

</div>

###### Encoding for the MOVS, shift or rotate by value variant

Applies when `(S == '1' && !(imm5 == '00000' && stype == '11'))`

<div>

    MOVS{<c>}{<q>}  <Rd>, <Rm> {, <shift> #<amount>}

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let m : integer = UInt(Rm);
    let setflags : boolean = (S == ‘1’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm5);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abd6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abd6" />

</div>

###### Encoding

<div>

    MOV{<c>}{<q>}  <Rd>, <Rm>

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(D::Rd);
    let m : integer = UInt(Rm);
    let setflags : boolean = FALSE;
    let shift_t : SRType = SRType_LSL;
    let shift_n : integer = 0;
    if d == 15 && InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3d1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3d1" />

</div>

###### Encoding

<div>

    MOV<c>{<q>}  <Rd>, <Rm> {, <shift> #<amount>} // (InITBlock())

</div>

<div>

    MOVS{<q>}  <Rd>, <Rm> {, <shift> #<amount>} // (Outside IT block)

</div>

###### Decode for this encoding

<div>

    let d : integer = UInt(Rd);
    let m : integer = UInt(Rm);
    let setflags : boolean = !InITBlock();
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(op, imm5);
    if op == ‘00’ && imm5 == ‘00000’ && InITBlock() then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `op == '00' && imm5 == '00000' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passed its condition code check.

- The instruction executes as `NOP`, as if it failed its condition code check.

- The instruction executes as `MOV` Rd, Rm.

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f3c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f3c" />

</div>

###### Encoding for the MOV, rotate right with extend variant

Applies when `(S == '0' && imm3 == '000' && imm2 == '00' && stype == '11')`

<div>

    MOV{<c>}{<q>}  <Rd>, <Rm>, RRX

</div>

###### Encoding for the MOV, shift or rotate by value variant

Applies when `(S == '0' && !(imm3 == '000' && imm2 == '00' && stype == '11'))`

<div>

    MOV{<c>}{<q>}  <Rd>, <Rm> {, <shift> #<amount>}

</div>

<div>

    MOV{<c>}.W  <Rd>, <Rm> {, LSL #0} // (<Rd>, <Rm> can be represented in T1)

</div>

<div>

    MOV<c>.W  <Rd>, <Rm> {, <shift> #<amount>} // (Inside IT block, and <Rd>, <Rm>, <shift>, <amount> can be represented in T2)

</div>

###### Encoding for the MOVS, rotate right with extend variant

Applies when `(S == '1' && imm3 == '000' && imm2 == '00' && stype == '11')`

<div>

    MOVS{<c>}{<q>}  <Rd>, <Rm>, RRX

</div>

###### Encoding for the MOVS, shift or rotate by value variant

Applies when `(S == '1' && !(imm3 == '000' && imm2 == '00' && stype == '11'))`

<div>

    MOVS{<c>}{<q>}  <Rd>, <Rm> {, <shift> #<amount>}

</div>

<div>

    MOVS.W  <Rd>, <Rm> {, <shift> #<amount>} // (Outside IT block, and <Rd>, <Rm>, <shift>, <amount> can be represented in T1 or T2)

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = UInt(Rd);
    let m : integer = UInt(Rm);
    let setflags : boolean = (S == ‘1’);
    let (shift_t, shift_n) : (SRType, integer) = DecodeImmShift(stype, imm3::imm2);
    // Armv8-A removes UNPREDICTABLE for R13
    if d == 15 || m == 15 then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_mov_r_c__5">​</a> <a href="" id="isa_mov_r_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_mov_r_qw_option">​</a> <a href="" id="isa_mov_r_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rd\>  
<a href="" id="isa_mov_r_rd__13">​</a>

For the “A1” variants: is the general-purpose destination register, encoded in the “Rd” field. If the PC is used:

- For the MOV variant, the instruction is a branch to the address calculated by the operation. This is an interworking branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>. Arm deprecates use of the instruction if `<Rn>` is the PC.
- For the MOVS variant, the instruction performs an exception return, that restores <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> from SPSR\_\<current_mode\>. Arm deprecates use of the instruction if \<Rn\> is not the LR, or if the optional shift or `RRX` argument is specified.

<a href="" id="isa_mov_r_d_rd">​</a>

For the “T1” variant: is the general-purpose destination register, encoded in the “D:Rd” field. If the PC is used:

- The instruction causes a branch to the address moved to the PC. This is a simple branch, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-3-The-general-purpose-registers--and-the-PC--in-AArch32-state?lang=en#beicjfeh">Pseudocode description of operations on the AArch32 general-purpose registers and the PC</a>.
- The instruction must either be outside an IT block or the last instruction of an IT block.

<a href="" id="isa_mov_r_rd__25">​</a>

For the “T2” and “T3” variants: is the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_mov_r_rm__6">​</a>

For the “A1” and “T1” variants: is the general-purpose source register, encoded in the “Rm” field. The PC can be used. Arm deprecates use of the instruction if `<Rd>` is the PC.

<a href="" id="isa_mov_r_rm__10">​</a>

For the “T2” and “T3” variants: is the general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_mov_r_shift_option__6">​</a>

For the “A1 MOV, shift or rotate by value”, “A1 MOVS, shift or rotate by value”, “T3 MOV, shift or rotate by value”, and “T3 MOVS, shift or rotate by value” variants: is the type of shift to be applied to the source register, encoded in “stype”:

| **stype** | **\<shift\>** |
|-----------|---------------|
| `00`      | `LSL`         |
| `01`      | `LSR`         |
| `10`      | `ASR`         |
| `11`      | `ROR`         |

<a href="" id="isa_mov_r_shift_option__10">​</a>

For the “T2” variants: is the type of shift to be applied to the source register, encoded in “op”:

| **op** | **\<shift\>** |
|--------|---------------|
| `00`   | `LSL`         |
| `01`   | `LSR`         |
| `10`   | `ASR`         |

<!-- -->

\<amount\>  
<a href="" id="isa_mov_r_amount__13">​</a>

For the “A1 MOV, shift or rotate by value” and “A1 MOVS, shift or rotate by value” variants: is the shift amount, in the range 0 to 31 (when \<shift\> = LSL), or 1 to 31 (when \<shift\> = ROR) or 1 to 32 (when \<shift\> = LSR or ASR), encoded in the “imm5” field as \<amount\> modulo 32.

<a href="" id="isa_mov_r_amount__11">​</a>

For the “T2” variants: is the shift amount, in the range 1 to 31 (when \<shift\> = LSL or ROR) or 1 to 32 (when \<shift\> = LSR or ASR), encoded in the “imm5” field as \<amount\> modulo 32.

<a href="" id="isa_mov_r_imm3_imm2__2">​</a>

For the “T3 MOV, shift or rotate by value” and “T3 MOVS, shift or rotate by value” variants: is the shift amount, in the range 0 to 31 (when \<shift\> = LSL) or 1 to 31 (when \<shift\> = ROR), or 1 to 32 (when \<shift\> = LSR or ASR), encoded in the “imm3:imm2” field as \<amount\> modulo 32.

###### Alias Conditions

| **Alias**          | **Of variant**                                                         | **Is preferred when**                                                                               |
|--------------------|------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| `ASRS (immediate)` | `T3 MOVS, shift or rotate by value, A1 MOVS, shift or rotate by value` | `S == '1' && stype == '10'`                                                                         |
| `ASRS (immediate)` | `T2`                                                                   | `op == '10' && !InITBlock()`                                                                        |
| `ASRS (immediate)` | `T3 MOVS, shift or rotate by value`                                    | `Unconditionally`                                                                                   |
| `ASR (immediate)`  | `T3 MOV, shift or rotate by value, A1 MOV, shift or rotate by value`   | `S == '0' && stype == '10'`                                                                         |
| `ASR (immediate)`  | `T2`                                                                   | `op == '10' && InITBlock()`                                                                         |
| `ASR (immediate)`  | `T3 MOV, shift or rotate by value`                                     | `Unconditionally`                                                                                   |
| `LSLS (immediate)` | `A1 MOVS, shift or rotate by value`                                    | `S == '1' && imm5 != '00000' && stype == '00'`                                                      |
| `LSLS (immediate)` | `T2`                                                                   | `op == '00' && imm5 != '00000' && !InITBlock()`                                                     |
| `LSLS (immediate)` | `T3 MOVS, shift or rotate by value`                                    | `(S == '1' && stype == '00' && !(imm3 == '000')) || (S == '1' && stype == '00' && !(imm2 == '00'))` |
| `LSLS (immediate)` | `T3 MOVS, shift or rotate by value`                                    | `Unconditionally`                                                                                   |
| `LSL (immediate)`  | `A1 MOV, shift or rotate by value`                                     | `S == '0' && imm5 != '00000' && stype == '00'`                                                      |
| `LSL (immediate)`  | `T2`                                                                   | `op == '00' && imm5 != '00000' && InITBlock()`                                                      |
| `LSL (immediate)`  | `T3 MOV, shift or rotate by value`                                     | `(S == '0' && stype == '00' && !(imm3 == '000')) || (S == '0' && stype == '00' && !(imm2 == '00'))` |
| `LSL (immediate)`  | `T3 MOV, shift or rotate by value`                                     | `Unconditionally`                                                                                   |
| `LSRS (immediate)` | `T3 MOVS, shift or rotate by value, A1 MOVS, shift or rotate by value` | `S == '1' && stype == '01'`                                                                         |
| `LSRS (immediate)` | `T2`                                                                   | `op == '01' && !InITBlock()`                                                                        |
| `LSRS (immediate)` | `T3 MOVS, shift or rotate by value`                                    | `Unconditionally`                                                                                   |
| `LSR (immediate)`  | `T3 MOV, shift or rotate by value, A1 MOV, shift or rotate by value`   | `S == '0' && stype == '01'`                                                                         |
| `LSR (immediate)`  | `T2`                                                                   | `op == '01' && InITBlock()`                                                                         |
| `LSR (immediate)`  | `T3 MOV, shift or rotate by value`                                     | `Unconditionally`                                                                                   |
| `RORS (immediate)` | `A1 MOVS, shift or rotate by value`                                    | `S == '1' && imm5 != '00000' && stype == '11'`                                                      |
| `RORS (immediate)` | `T3 MOVS, shift or rotate by value`                                    | `(S == '1' && stype == '11' && !(imm3 == '000')) || (S == '1' && stype == '11' && !(imm2 == '00'))` |
| `ROR (immediate)`  | `A1 MOV, shift or rotate by value`                                     | `S == '0' && imm5 != '00000' && stype == '11'`                                                      |
| `ROR (immediate)`  | `T3 MOV, shift or rotate by value`                                     | `(S == '0' && stype == '11' && !(imm3 == '000')) || (S == '0' && stype == '11' && !(imm2 == '00'))` |
| `RRXS`             | `A1 MOVS, rotate right with extend`                                    | `S == '1' && imm5 == '00000' && stype == '11'`                                                      |
| `RRXS`             | `T3 MOVS, rotate right with extend`                                    | `S == '1' && imm3 == '000' && imm2 == '00' && stype == '11'`                                        |
| `RRX`              | `A1 MOV, rotate right with extend`                                     | `S == '0' && imm5 == '00000' && stype == '11'`                                                      |
| `RRX`              | `T3 MOV, rotate right with extend`                                     | `S == '0' && imm3 == '000' && imm2 == '00' && stype == '11'`                                        |

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        let (shifted, carry) : (bits(32), bit) = Shift_C{32}(R(m), shift_t, shift_n, PSTATE.C);
        let result : bits(32) = shifted;
        if d == 15 then
            if setflags then
                ALUExceptionReturn(result);
            else
                ALUWritePC(result);
            end;
        else
            R(d) = result;
            if setflags then
                PSTATE.N = result[31];
                PSTATE.Z = IsZeroBit{32}(result);
                PSTATE.C = carry;
                // PSTATE.V unchanged
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
