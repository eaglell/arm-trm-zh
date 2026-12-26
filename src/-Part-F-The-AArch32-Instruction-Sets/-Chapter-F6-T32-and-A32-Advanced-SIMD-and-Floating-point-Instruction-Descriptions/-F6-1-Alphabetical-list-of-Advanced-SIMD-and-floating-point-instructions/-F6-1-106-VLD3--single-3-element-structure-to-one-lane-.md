##### ​F6.1.106 VLD3 (single 3-element structure
to one lane)

##### F6.1.106 VLD3 (single 3-element structure to one lane)

Load single 3-element structure to one lane of three registers loads one 3-element structure from memory into corresponding elements of three registers. Elements of the registers that are not loaded are unchanged. For details of the addressing mode, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_a1">A1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_a2">A2</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_a3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_a3">A3</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_t2">T2</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-106-VLD3--single-3-element-structure-to-one-lane-?lang=en#isa_vld3_1_iclass_t3">T3</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0a9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0a9" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then See(“VLD3 (single 3-element structure to all lanes)”); end;
    if index_align[0] != ‘0’ then Undefined(); end;
    let ebytes : integer{} = 1;
    let index : integer = UInt(index_align[3:1]);
    let inc : integer = 1;
    let d : integer = UInt(D::Vd);
    let d2 : integer = d + inc;
    let d3 : integer = d2 + inc;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d3 > 31 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d3 > 31`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- One or more of the SIMD and floating-point registers are <span class="small">UNKNOWN</span>. If the instruction specifies writeback, the base register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any general-purpose registers.

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aae8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aae8" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then See(“VLD3 (single 3-element structure to all lanes)”); end;
    if index_align[0] != ‘0’ then Undefined(); end;
    let ebytes : integer{} = 2;
    let index : integer = UInt(index_align[3:2]);
    let inc : integer = if index_align[1] == ‘0’ then 1 else 2;
    let d : integer = UInt(D::Vd);
    let d2 : integer = d + inc;
    let d3 : integer = d2 + inc;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d3 > 31 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d3 > 31`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- One or more of the SIMD and floating-point registers are <span class="small">UNKNOWN</span>. If the instruction specifies writeback, the base register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any general-purpose registers.

###### A3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a68b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a68b" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then See(“VLD3 (single 3-element structure to all lanes)”); end;
    if index_align[1:0] != ‘00’ then Undefined(); end;
    let ebytes : integer{} = 4;
    let index : integer = UInt(index_align[3]);
    let inc : integer = if index_align[2] == ‘0’ then 1 else 2;
    let d : integer = UInt(D::Vd);
    let d2 : integer = d + inc;
    let d3 : integer = d2 + inc;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d3 > 31 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d3 > 31`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- One or more of the SIMD and floating-point registers are <span class="small">UNKNOWN</span>. If the instruction specifies writeback, the base register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any general-purpose registers.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898df?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898df" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then See(“VLD3 (single 3-element structure to all lanes)”); end;
    if index_align[0] != ‘0’ then Undefined(); end;
    let ebytes : integer{} = 1;
    let index : integer = UInt(index_align[3:1]);
    let inc : integer = 1;
    let d : integer = UInt(D::Vd);
    let d2 : integer = d + inc;
    let d3 : integer = d2 + inc;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d3 > 31 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d3 > 31`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- One or more of the SIMD and floating-point registers are <span class="small">UNKNOWN</span>. If the instruction specifies writeback, the base register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any general-purpose registers.

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a734?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a734" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then See(“VLD3 (single 3-element structure to all lanes)”); end;
    if index_align[0] != ‘0’ then Undefined(); end;
    let ebytes : integer{} = 2;
    let index : integer = UInt(index_align[3:2]);
    let inc : integer = if index_align[1] == ‘0’ then 1 else 2;
    let d : integer = UInt(D::Vd);
    let d2 : integer = d + inc;
    let d3 : integer = d2 + inc;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d3 > 31 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d3 > 31`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- One or more of the SIMD and floating-point registers are <span class="small">UNKNOWN</span>. If the instruction specifies writeback, the base register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any general-purpose registers.

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab7f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab7f" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VLD3{<c>}{<q>}.<size>  <list>, [<Rn>], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then See(“VLD3 (single 3-element structure to all lanes)”); end;
    if index_align[1:0] != ‘00’ then Undefined(); end;
    let ebytes : integer{} = 4;
    let index : integer = UInt(index_align[3]);
    let inc : integer = if index_align[2] == ‘0’ then 1 else 2;
    let d : integer = UInt(D::Vd);
    let d2 : integer = d + inc;
    let d3 : integer = d2 + inc;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d3 > 31 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d3 > 31`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- One or more of the SIMD and floating-point registers are <span class="small">UNKNOWN</span>. If the instruction specifies writeback, the base register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any general-purpose registers.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegbcjib" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegbcjib">VLD3 (single 3-element structure to one lane)</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vld3_1_al_option__3">​</a>

For the “A1”, “A2”, and “A3” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vld3_1_al_option__6">​</a>

For the “T1”, “T2”, and “T3” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vld3_1_qw_option">​</a> <a href="" id="isa_vld3_1_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<size\>  
<a href="" id="isa_vld3_1_size_option">​</a>

Is the data size, encoded in “size”:

| **size** | **\<size\>** |
|----------|--------------|
| `00`     | `8`          |
| `01`     | `16`         |
| `10`     | `32`         |

<!-- -->

\<list\>  
<a href="" id="isa_vld3_1_registers__23">​</a>

Is a list containing the 64-bit names of the three SIMD&FP registers holding the element.

The list must be one of:

`{ <Dd>[<index>], <Dd+1>[<index>], <Dd+2>[<index>] }`  
Single-spaced registers, encoded as “spacing” = 0.

`{ <Dd>[<index>], <Dd+2>[<index>], <Dd+4>[<index>] }`  
Double-spaced registers, encoded as “spacing” = 1. Not permitted when `<size>` == 8.

The encoding of “spacing” depends on `<size>`:

`<size>` == 8  
“spacing” is encoded in the “index_align\<0\>” field.

`<size>` == 16  
“spacing” is encoded in the “index_align\<1\>” field, and “index_align\<0\>” is set to 0.

`<size>` == 32  
“spacing” is encoded in the “index_align\<2\>” field, and “index_align\<1:0\>” is set to `'00'`.

The register `<Dd>` is encoded in the “D:Vd” field.

The permitted values and encoding of `<index>` depend on `<size>`:

`<size>` == 8  
`<index>` is in the range 0 to 7, encoded in the “index_align\<3:1\>” field.

`<size>` == 16  
`<index>` is in the range 0 to 3, encoded in the “index_align\<3:2\>” field.

`<size>` == 32  
`<index>` is 0 or 1, encoded in the “index_align\<3\>” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_vld3_1_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

\<Rm\>  
<a href="" id="isa_vld3_1_rm__18">​</a>

Is the general-purpose index register containing an offset applied after the access, encoded in the “Rm” field.

For more information about the variants of this instruction, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

Alignment

Standard alignment rules apply, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support?lang=en#chdidcci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-8-Alignment-support?lang=en#chdidcci">Alignment support</a>.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        let address : bits(32) = R(n);
        let dest : bits(64) = D(d);
        let element : bits(8*ebytes) = MemU{8*ebytes}(address);
        D(d) = SetElem{64, 8*ebytes}(dest, index, element);
        let dest2 : bits(64) = D(d2);
        let element2 : bits(8*ebytes) = MemU{8*ebytes}(address+ebytes);
        D(d2) = SetElem{64, 8*ebytes}(dest2, index, element2);
        let dest3 : bits(64) = D(d3);
        let element3 : bits(8*ebytes) = MemU{8*ebytes}(address+2*ebytes);
        D(d3) = SetElem{64, 8*ebytes}(dest3, index, element3);
        if wback then
            if register_index then
                R(n) = R(n) + R(m);
            else
                R(n) = R(n) + 3*ebytes;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
