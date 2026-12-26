##### ​F6.1.237 VST1 (multiple single
elements)

##### F6.1.237 VST1 (multiple single elements)

Store multiple single elements from one, two, three, or four registers

Store multiple single elements from one, two, three, or four registers stores elements to memory from one, two, three, or four registers, without interleaving. Every element of each register is stored. For details of the addressing mode, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_a1">A1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_a2">A2</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_a3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_a3">A3</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_a4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_a4">A4</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_t1">T1</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_t2">T2</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_t3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_t3">T3</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_t4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-237-VST1--multiple-single-elements-?lang=en#isa_vst1_m_iclass_t4">T4</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af63?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af63" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if align[1] == ‘1’ then Undefined(); end;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let regs : integer = 1;
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 then UnpredictableProcedure(); end;

</div>

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2a6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2a6" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if align == ‘11’ then Undefined(); end;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let regs : integer = 2;
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d+regs > 32 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d+regs > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### A3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a866?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a866" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if align[1] == ‘1’ then Undefined(); end;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let regs : integer = 3;
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d+regs > 32 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d+regs > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### A4

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fd4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fd4" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let regs : integer = 4;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d+regs > 32 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d+regs > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a515?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a515" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if align[1] == ‘1’ then Undefined(); end;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let regs : integer = 1;
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 then UnpredictableProcedure(); end;

</div>

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b18c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b18c" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if align == ‘11’ then Undefined(); end;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let regs : integer = 2;
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d+regs > 32 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d+regs > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### T3

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b199?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b199" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if align[1] == ‘1’ then Undefined(); end;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let regs : integer = 3;
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d+regs > 32 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d+regs > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### T4

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0e6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0e6" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST1{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    let regs : integer = 4;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d+regs > 32 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d+regs > 32`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegbbhgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegbbhgc">VST1 (multiple single elements)</a>.

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-18-Advanced-SIMD-element-or-structure-load-store?lang=en#t32_encoding_index_vldst" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-18-Advanced-SIMD-element-or-structure-load-store?lang=en#t32_encoding_index_vldst">Advanced SIMD element or structure load/store</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-24-Advanced-SIMD-element-or-structure-load-store?lang=en#a32_encoding_index_advsimdls" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-24-Advanced-SIMD-element-or-structure-load-store?lang=en#a32_encoding_index_advsimdls">Advanced SIMD element or structure load/store</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vst1_m_al_option__3">​</a>

For the “A1”, “A2”, “A3”, and “A4” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vst1_m_al_option__6">​</a>

For the “T1”, “T2”, “T3”, and “T4” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vst1_m_qw_option">​</a> <a href="" id="isa_vst1_m_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<size\>  
<a href="" id="isa_vst1_m_size_option__3">​</a>

Is the data size, encoded in “size”:

| **size** | **\<size\>** |
|----------|--------------|
| `00`     | `8`          |
| `01`     | `16`         |
| `10`     | `32`         |
| `11`     | `64`         |

<!-- -->

\<list\>  
<a href="" id="isa_vst1_m_registers__18">​</a>

Is a list containing the 64-bit names of the SIMD&FP registers.

The list must be one of:

`{ <Dd> }`  
Single register. Selects the A1 and T1 encodings of the instruction.

`{ <Dd>, <Dd+1> }`  
Two single-spaced registers. Selects the A2 and T2 encodings of the instruction.

`{ <Dd>, <Dd+1>, <Dd+2> }`  
Three single-spaced registers. Selects the A3 and T3 encodings of the instruction.

`{ <Dd>, <Dd+1>, <Dd+2>, <Dd+3> }`  
Four single-spaced registers. Selects the A4 and T4 encodings of the instruction.

The register `<Dd>` is encoded in the “D:Vd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_vst1_m_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

\<align\>  
<a href="" id="isa_vst1_m_align__5">​</a>

Is the optional alignment.

Whenever `<align>` is omitted, the standard alignment is used, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-6-Alignment-support/-E2-6-2-Unaligned-data-access?lang=en#chdijihg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-6-Alignment-support/-E2-6-2-Unaligned-data-access?lang=en#chdijihg">Unaligned data access</a>, and is encoded in the “align” field as `'00'`.

Whenever `<align>` is present, the permitted values are:

64  
64-bit alignment, encoded in the “align” field as `'01'`.

128  
128-bit alignment, encoded in the “align” field as `'10'`. Available only if `<list>` contains two or four registers.

256  
256-bit alignment, encoded in the “align” field as `'11'`. Available only if `<list>` contains four registers.

`:` is the preferred separator before the `<align>` value, but the alignment can be specified as `@<align>`, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

<!-- -->

\<Rm\>  
<a href="" id="isa_vst1_m_rm__18">​</a>

Is the general-purpose index register containing an offset applied after the access, encoded in the “Rm” field.

For more information about `<Rn>`, `!`, and `<Rm>`, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        var address : bits(32) = R(n);
        let nontemporal : boolean = FALSE;
        let privileged : boolean  = PSTATE.EL != EL0;
        let tagchecked : boolean  = FALSE;
        let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_STORE, nontemporal,
                                            tagchecked, privileged);
        if !IsAlignedSize(address, alignment) then
            let fault : FaultRecord = AlignmentFault(accdesc, ZeroExtend{64}(address));
            AArch32_Abort(fault);
        end;
        for r = 0 to regs-1 do
            for e = 0 to elements-1 do
                if ebytes != 8 then
                    MemU{8*ebytes}(address) = GetElem{8*ebytes, 64}(D(d+r), e);
                else
                    if !IsAlignedSize(address, ebytes) && AlignmentEnforced() then
                        let fault : FaultRecord = AlignmentFault(accdesc, ZeroExtend{64}(address));
                        AArch32_Abort(fault);
                    end;
                    let data : bits(64) = GetElem{64, 64}(D(d+r), e);
                    if BigEndian(AccessType_ASIMD) then
                        MemU{32}(address) = data[63:32];
                        MemU{32}(address+4) = data[31:0];
                    else
                        MemU{32}(address) = data[31:0];
                        MemU{32}(address+4) = data[63:32];
                    end;
                end;
                address = address + ebytes;
            end;
        end;
        if wback then
            if register_index then
                R(n) = R(n) + R(m);
            else
                R(n) = R(n) + 8*regs;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
