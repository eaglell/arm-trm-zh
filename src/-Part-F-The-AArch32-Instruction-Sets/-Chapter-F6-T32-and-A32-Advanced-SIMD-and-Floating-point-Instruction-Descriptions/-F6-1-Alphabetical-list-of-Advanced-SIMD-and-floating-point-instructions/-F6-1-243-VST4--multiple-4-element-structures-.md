##### ​F6.1.243 VST4 (multiple 4-element
structures)

##### F6.1.243 VST4 (multiple 4-element structures)

Store multiple 4-element structures from four registers stores multiple 4-element structures to memory from four registers, with interleaving. For more information, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-11-Advanced-SIMD-and-floating-point-load-store-instructions/-F2-11-1-Element-and-structure-load-store-instructions?lang=en#babhjagf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-11-Advanced-SIMD-and-floating-point-load-store-instructions/-F2-11-1-Element-and-structure-load-store-instructions?lang=en#babhjagf">Element and structure load/store instructions</a>. Every element of each register is saved. For details of the addressing mode, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-243-VST4--multiple-4-element-structures-?lang=en#isa_vst4_m_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-243-VST4--multiple-4-element-structures-?lang=en#isa_vst4_m_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-243-VST4--multiple-4-element-structures-?lang=en#isa_vst4_m_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-243-VST4--multiple-4-element-structures-?lang=en#isa_vst4_m_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4b8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4b8" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then Undefined(); end;
    if itype != ‘000x’ then See(“Related encodings”); end;
    let inc : integer = if itype[0] == ‘0’ then 1 else 2;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let d2 : integer = d + inc;
    let d3 : integer = d2 + inc;
    let d4 : integer = d3 + inc;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d4 > 31 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d4 > 31`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa5c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa5c" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VST4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VST4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VST4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then Undefined(); end;
    if itype != ‘000x’ then See(“Related encodings”); end;
    let inc : integer = if itype[0] == ‘0’ then 1 else 2;
    let alignment : integer{} = if align == ‘00’ then 1 else 4 << UInt(align);
    let ebytes : integer{} = 1 << UInt(size);
    let elements : integer = 8 DIV ebytes;
    let d : integer = UInt(D::Vd);
    let d2 : integer = d + inc;
    let d3 : integer = d2 + inc;
    let d4 : integer = d3 + inc;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let wback : boolean = (m != 15);
    let register_index : boolean = (m != 15 && m != 13);
    if n == 15 || d4 > 31 then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `d4 > 31`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The memory locations specified by the instruction and the number of registers specified by the instruction become <span class="small">UNKNOWN</span>. If the instruction specifies writeback, then that register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any other memory locations.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegjjdeh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#cegjjdeh">VST4 (multiple 4-element structures)</a>.

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-18-Advanced-SIMD-element-or-structure-load-store?lang=en#t32_encoding_index_vldst" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-18-Advanced-SIMD-element-or-structure-load-store?lang=en#t32_encoding_index_vldst">Advanced SIMD element or structure load/store</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-24-Advanced-SIMD-element-or-structure-load-store?lang=en#a32_encoding_index_advsimdls" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-24-Advanced-SIMD-element-or-structure-load-store?lang=en#a32_encoding_index_advsimdls">Advanced SIMD element or structure load/store</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vst4_m_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vst4_m_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vst4_m_qw_option">​</a> <a href="" id="isa_vst4_m_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<size\>  
<a href="" id="isa_vst4_m_size_option">​</a>

Is the data size, encoded in “size”:

| **size** | **\<size\>** |
|----------|--------------|
| `00`     | `8`          |
| `01`     | `16`         |
| `10`     | `32`         |

<!-- -->

\<list\>  
<a href="" id="isa_vst4_m_registers__17">​</a>

Is a list containing the 64-bit names of the SIMD&FP registers.

The list must be one of:

`{ <Dd>, <Dd+1>, <Dd+2>, <Dd+3> }`  
Single-spaced registers, encoded in the “itype” field as `'0000'`.

`{ <Dd>, <Dd+2>, <Dd+4>, <Dd+6> }`  
Double-spaced registers, encoded in the “itype” field as `'0001'`.

The register `<Dd>` is encoded in the “D:Vd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_vst4_m_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

\<align\>  
<a href="" id="isa_vst4_m_align__4">​</a>

Is the optional alignment.

Whenever `<align>` is omitted, the standard alignment is used, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-6-Alignment-support/-E2-6-2-Unaligned-data-access?lang=en#chdijihg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-6-Alignment-support/-E2-6-2-Unaligned-data-access?lang=en#chdijihg">Unaligned data access</a>, and is encoded in the “align” field as `'00'`.

Whenever `<align>` is present, the permitted values are:

64  
64-bit alignment, encoded in the “align” field as `'01'`.

128  
128-bit alignment, encoded in the “align” field as `'10'`.

256  
256-bit alignment, encoded in the “align” field as `'11'`.

`:` is the preferred separator before the `<align>` value, but the alignment can be specified as `@<align>`, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

<!-- -->

\<Rm\>  
<a href="" id="isa_vst4_m_rm__18">​</a>

Is the general-purpose index register containing an offset applied after the access, encoded in the “Rm” field.

For more information about the variants of this instruction, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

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
        for e = 0 to elements-1 do
            MemU{8*ebytes}(address         ) = GetElem{8*ebytes, 64}(D(d), e);
            MemU{8*ebytes}(address+ebytes  ) = GetElem{8*ebytes, 64}(D(d2), e);
            MemU{8*ebytes}(address+2*ebytes) = GetElem{8*ebytes, 64}(D(d3), e);
            MemU{8*ebytes}(address+3*ebytes) = GetElem{8*ebytes, 64}(D(d4), e);
            address = address + 4*ebytes;
        end;
        if wback then
            if register_index then
                R(n) = R(n) + R(m);
            else
                R(n) = R(n) + 32;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
