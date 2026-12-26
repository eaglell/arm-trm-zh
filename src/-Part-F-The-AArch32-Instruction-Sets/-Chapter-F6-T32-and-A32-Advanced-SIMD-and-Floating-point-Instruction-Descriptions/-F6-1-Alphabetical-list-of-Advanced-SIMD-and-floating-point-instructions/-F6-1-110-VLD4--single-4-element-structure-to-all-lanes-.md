##### ​F6.1.110 VLD4 (single 4-element structure
to all lanes)

##### F6.1.110 VLD4 (single 4-element structure to all lanes)

Load single 4-element structure and replicate to all lanes of four registers

Load single 4-element structure and replicate to all lanes of four registers loads one 4-element structure from memory into all lanes of four registers. For details of the addressing mode, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-110-VLD4--single-4-element-structure-to-all-lanes-?lang=en#isa_vld4_a_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-110-VLD4--single-4-element-structure-to-all-lanes-?lang=en#isa_vld4_a_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-110-VLD4--single-4-element-structure-to-all-lanes-?lang=en#isa_vld4_a_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-110-VLD4--single-4-element-structure-to-all-lanes-?lang=en#isa_vld4_a_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a509?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a509" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VLD4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VLD4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VLD4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ && a == ‘0’ then Undefined(); end;
    let ebytes : integer{} = if size == ‘11’ then 4 else 1 << UInt(size);
    let alignment : integer{} = (if a == ‘0’ && size != ‘11’ then 1
                                  else 4 << (UInt(size[1]) + UInt(size[0])));
    let inc : integer = if T == ‘0’ then 1 else 2;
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

- One or more of the SIMD and floating-point registers are <span class="small">UNKNOWN</span>. If the instruction specifies writeback, the base register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any general-purpose registers.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abfd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abfd" />

</div>

###### Encoding for the Offset variant

Applies when `(Rm == '1111')`

<div>

    VLD4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm == '1101')`

<div>

    VLD4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}]!

</div>

###### Encoding for the Post-indexed variant

Applies when `(Rm != '11x1')`

<div>

    VLD4{<c>}{<q>}.<size>  <list>, [<Rn>{:<align>}], <Rm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ && a == ‘0’ then Undefined(); end;
    let ebytes : integer{} = if size == ‘11’ then 4 else 1 << UInt(size);
    let alignment : integer{} = (if a == ‘0’ && size != ‘11’ then 1
                                  else 4 << (UInt(size[1]) + UInt(size[0])));
    let inc : integer = if T == ‘0’ then 1 else 2;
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

- One or more of the SIMD and floating-point registers are <span class="small">UNKNOWN</span>. If the instruction specifies writeback, the base register becomes <span class="small">UNKNOWN</span>. This behavior does not affect any general-purpose registers.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>, and particularly <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#ceggchbb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-31-CONSTRAINED-UNPREDICTABLE-behavior--T32-and-A32-Advanced-SIMD-and-floating-point-instructions?lang=en#ceggchbb">VLD4 (single 4-element structure to all lanes)</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vld4_a_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vld4_a_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vld4_a_qw_option">​</a> <a href="" id="isa_vld4_a_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<size\>  
<a href="" id="isa_vld4_a_size_option__2">​</a>

Is the data size, encoded in “size”:

| **size** | **\<size\>** |
|----------|--------------|
| `00`     | `8`          |
| `01`     | `16`         |
| `1x`     | `32`         |

<!-- -->

\<list\>  
<a href="" id="isa_vld4_a_registers__16">​</a>

Is a list containing the 64-bit names of four SIMD&FP registers.

The list must be one of:

`{ <Dd>[], <Dd+1>[], <Dd+2>[], <Dd+3>[] }`  
Single-spaced registers, encoded in the “T” field as 0.

`{ <Dd>[], <Dd+2>[], <Dd+4>[], <Dd+6>[] }`  
Double-spaced registers, encoded in the “T” field as 1.

The register `<Dd>` is encoded in the “D:Vd” field.

<!-- -->

\<Rn\>  
<a href="" id="isa_vld4_a_rn__12">​</a>

Is the general-purpose base register, encoded in the “Rn” field.

<!-- -->

\<align\>  
<a href="" id="isa_vld4_a_align__3">​</a>

Is the optional alignment.

Whenever `<align>` is omitted, the standard alignment is used, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-6-Alignment-support/-E2-6-2-Unaligned-data-access?lang=en#chdijihg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-6-Alignment-support/-E2-6-2-Unaligned-data-access?lang=en#chdijihg">Unaligned data access</a>, and is encoded in the “a” field as 0.

Whenever `<align>` is present, the permitted values and encoding depend on `<size>`:

`<size>` == 8  
`<align>` is 32, meaning 32-bit alignment, encoded in the “a” field as 1.

`<size>` == 16  
`<align>` is 64, meaning 64-bit alignment, encoded in the “a” field as 1.

`<size>` == 32  
`<align>` can be 64 or 128. 64-bit alignment is encoded in the “a:size\<0\>” field as `'10'`, and 128-bit alignment is encoded in the “a:size\<0\>” field as `'11'`.

`:` is the preferred separator before the `<align>` value, but the alignment can be specified as `@<align>`, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

<!-- -->

\<Rm\>  
<a href="" id="isa_vld4_a_rm__18">​</a>

Is the general-purpose index register containing an offset applied after the access, encoded in the “Rm” field.

For more information about the variants of this instruction, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-2-The-Advanced-SIMD-addressing-mode?lang=en#cjaefebe">Advanced SIMD addressing mode</a>.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        let address : bits(32) = R(n);
        let nontemporal : boolean = FALSE;
        let privileged : boolean  = PSTATE.EL != EL0;
        let tagchecked : boolean  = FALSE;
        let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_LOAD, nontemporal,
                                            tagchecked, privileged);
        if !IsAlignedSize(address, alignment) then
            let fault : FaultRecord = AlignmentFault(accdesc, ZeroExtend{64}(address));
            AArch32_Abort(fault);
        end;
        let esize : integer{} = ebytes * 8;
        let element1 : bits(esize) = MemU{8*ebytes}(address);
        let element2 : bits(esize) = MemU{8*ebytes}(address+ebytes);
        let element3 : bits(esize) = MemU{8*ebytes}(address+2*ebytes);
        let element4 : bits(esize) = MemU{8*ebytes}(address+3*ebytes);
        D(d) = Replicate{64}(element1);
        D(d2) = Replicate{64}(element2);
        D(d3) = Replicate{64}(element3);
        D(d4) = Replicate{64}(element4);
        if wback then
            if register_index then
                R(n) = R(n) + R(m);
            else
                R(n) = R(n) + 4*ebytes;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
