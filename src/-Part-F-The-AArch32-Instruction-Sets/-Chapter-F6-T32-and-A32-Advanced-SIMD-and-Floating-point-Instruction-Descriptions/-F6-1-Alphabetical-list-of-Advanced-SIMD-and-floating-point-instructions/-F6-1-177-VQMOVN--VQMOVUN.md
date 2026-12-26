##### ​F6.1.177 VQMOVN, VQMOVUN

##### F6.1.177 VQMOVN, VQMOVUN

Vector Saturating Move and Narrow copies each element of the operand vector to the corresponding element of the destination vector.

The operand is a quadword vector. The elements can be any one of:

- 16-bit, 32-bit, or 64-bit signed integers.
- 16-bit, 32-bit, or 64-bit unsigned integers.

The result is a doubleword vector. The elements are half the length of the operand vector elements. If the operand is unsigned, the results are unsigned. If the operand is signed, the results can be signed or unsigned.

If any of the results overflow, they are saturated. The cumulative saturation bit, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>.QC, is set if saturation occurs. For details, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-2-Core-data-types-and-arithmetic-in-AArch32-state?lang=en#beihabgj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-2-Core-data-types-and-arithmetic-in-AArch32-state?lang=en#beihabgj">Pseudocode details of saturation</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

This instruction is used by the pseudo-instructions <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-184-VQRSHRN--zero-?lang=en#isa_vqrshrn_vqmovn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-184-VQRSHRN--zero-?lang=en#isa_vqrshrn_vqmovn">VQRSHRN (zero)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-185-VQRSHRUN--zero-?lang=en#isa_vqrshrun_vqmovn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-185-VQRSHRUN--zero-?lang=en#isa_vqrshrun_vqmovn">VQRSHRUN (zero)</a>, <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-189-VQSHRN--zero-?lang=en#isa_vqshrn_vqmovn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-189-VQSHRN--zero-?lang=en#isa_vqshrn_vqmovn">VQSHRN (zero)</a>, and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-190-VQSHRUN--zero-?lang=en#isa_vqshrun_vqmovn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-190-VQSHRUN--zero-?lang=en#isa_vqshrun_vqmovn">VQSHRUN (zero)</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-177-VQMOVN--VQMOVUN?lang=en#isa_vqmovn_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-177-VQMOVN--VQMOVUN?lang=en#isa_vqmovn_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-177-VQMOVN--VQMOVUN?lang=en#isa_vqmovn_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-177-VQMOVN--VQMOVUN?lang=en#isa_vqmovn_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8992d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8992d" />

</div>

###### Encoding for the Signed result variant

Applies when `(op == '1x')`

<div>

    VQMOVN{<c>}{<q>}.<dt>  <Dd>, <Qm>

</div>

###### Encoding for the Unsigned result variant

Applies when `(op == '01')`

<div>

    VQMOVUN{<c>}{<q>}.<dt>  <Dd>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘00’ then See(“VMOVN”); end;
    if size == ‘11’ || Vm[0] == ‘1’ then Undefined(); end;
    let src_unsigned : boolean = (op == ‘11’);
    let dest_unsigned : boolean = (op[0] == ‘1’);
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad44?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad44" />

</div>

###### Encoding for the Signed result variant

Applies when `(op == '1x')`

<div>

    VQMOVN{<c>}{<q>}.<dt>  <Dd>, <Qm>

</div>

###### Encoding for the Unsigned result variant

Applies when `(op == '01')`

<div>

    VQMOVUN{<c>}{<q>}.<dt>  <Dd>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if op == ‘00’ then See(“VMOVN”); end;
    if size == ‘11’ || Vm[0] == ‘1’ then Undefined(); end;
    let src_unsigned : boolean = (op == ‘11’);
    let dest_unsigned : boolean = (op[0] == ‘1’);
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vqmovn_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vqmovn_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vqmovn_qw_option">​</a> <a href="" id="isa_vqmovn_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vqmovn_dt_option__37">​</a>

For the “A1 Signed result” and “T1 Signed result” variants: is the data type for the elements of the operand, encoded in “op:size”:

| **op** | **size** | **\<dt\>** |
|--------|----------|------------|
| `10`   | `00`     | `S16`      |
| `10`   | `01`     | `S32`      |
| `10`   | `10`     | `S64`      |
| `1x`   | `11`     | `RESERVED` |
| `11`   | `00`     | `U16`      |
| `11`   | `01`     | `U32`      |
| `11`   | `10`     | `U64`      |

<a href="" id="isa_vqmovn_dt_option__35">​</a>

For the “A1 Unsigned result” and “T1 Unsigned result” variants: is the data type for the elements of the operand, encoded in “size”:

| **size** | **\<dt\>** |
|----------|------------|
| `00`     | `S16`      |
| `01`     | `S32`      |
| `10`     | `S64`      |
| `11`     | `RESERVED` |

<!-- -->

\<Dd\>  
<a href="" id="isa_vqmovn_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Qm\>  
<a href="" id="isa_vqmovn_m_vm__8">​</a>

Is the 128-bit name of the SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        for e = 0 to elements-1 do
            let opelt : bits(2*esize) = GetElem{2*esize, 128}(Qin(m>>1), e);
            let element : integer = if src_unsigned then UInt(opelt) else SInt(opelt);
            let (res, sat) : (bits(esize), boolean) = SatQ{esize}(element, dest_unsigned);
            let dest : bits(64) = D(d);
            D(d) = SetElem{64, esize}(dest, e, res);
            if sat then FPSCR().QC = ‘1’; end;
        end;
    end;

</div>
