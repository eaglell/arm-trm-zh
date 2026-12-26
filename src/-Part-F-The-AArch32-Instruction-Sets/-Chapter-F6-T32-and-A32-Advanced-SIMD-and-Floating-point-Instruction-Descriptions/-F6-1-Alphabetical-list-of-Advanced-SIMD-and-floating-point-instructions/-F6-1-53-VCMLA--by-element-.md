##### ​F6.1.53 VCMLA
(by element)

##### F6.1.53 VCMLA (by element)

Vector Complex Multiply Accumulate (by element).

This instruction operates on complex numbers that are represented in SIMD&FP registers as pairs of elements, with the more significant element holding the imaginary part of the number and the less significant element holding the real part of the number. Each element holds a floating-point value. It performs the following calculation on complex numbers from the first source register and the destination register with the specified complex number from the second source register:

- Considering the complex number from the second source register on an Argand diagram, the number is rotated counterclockwise by 0, 90, 180, or 270 degrees.
- The two elements of the transformed complex number are multiplied by:
  - The real element of the complex number from the first source register, if the transformation was a rotation by 0 or 180 degrees.
  - The imaginary element of the complex number from the first source register, if the transformation was a rotation by 90 or 270 degrees.
- The complex number resulting from that multiplication is added to the complex number from the destination register.

The multiplication and addition operations are performed as a fused multiply-add, without any intermediate rounding.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-53-VCMLA--by-element-?lang=en#isa_vcmla_s_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-53-VCMLA--by-element-?lang=en#isa_vcmla_s_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-53-VCMLA--by-element-?lang=en#isa_vcmla_s_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-53-VCMLA--by-element-?lang=en#isa_vcmla_s_iclass_t1">T1</a>).

###### A1

###### (FEAT_FCMA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bee?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bee" />

</div>

###### Encoding for the 64-bit SIMD vector of half-precision floating-point variant

Applies when `(S == '0' && Q == '0')`

<div>

    VCMLA{<q>}.F16  <Dd>, <Dn>, <Dm>[<index>], #<rotate>

</div>

###### Encoding for the 64-bit SIMD vector of single-precision floating-point variant

Applies when `(S == '1' && Q == '0')`

<div>

    VCMLA{<q>}.F32  <Dd>, <Dn>, <Dm>[0], #<rotate>

</div>

###### Encoding for the 128-bit SIMD vector of half-precision floating-point variant

Applies when `(S == '0' && Q == '1')`

<div>

    VCMLA{<q>}.F16  <Qd>, <Qn>, <Dm>[<index>], #<rotate>

</div>

###### Encoding for the 128-bit SIMD vector of single-precision floating-point variant

Applies when `(S == '1' && Q == '1')`

<div>

    VCMLA{<q>}.F32  <Qd>, <Qn>, <Dm>[0], #<rotate>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FCMA) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = if S == ‘1’ then UInt(M::Vm) else UInt(Vm);
    let index : integer = if S == ‘1’ then 0 else UInt(M);
    let esize : integer{} = 16 << UInt(S);
    if !IsFeatureImplemented(FEAT_FP16) && esize == 16 then Undefined(); end;
    let elements : integer = 64 DIV esize;
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T1

###### (FEAT_FCMA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b79?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b79" />

</div>

###### Encoding for the 64-bit SIMD vector of half-precision floating-point variant

Applies when `(S == '0' && Q == '0')`

<div>

    VCMLA{<q>}.F16  <Dd>, <Dn>, <Dm>[<index>], #<rotate>

</div>

###### Encoding for the 64-bit SIMD vector of single-precision floating-point variant

Applies when `(S == '1' && Q == '0')`

<div>

    VCMLA{<q>}.F32  <Dd>, <Dn>, <Dm>[0], #<rotate>

</div>

###### Encoding for the 128-bit SIMD vector of half-precision floating-point variant

Applies when `(S == '0' && Q == '1')`

<div>

    VCMLA{<q>}.F16  <Qd>, <Qn>, <Dm>[<index>], #<rotate>

</div>

###### Encoding for the 128-bit SIMD vector of single-precision floating-point variant

Applies when `(S == '1' && Q == '1')`

<div>

    VCMLA{<q>}.F32  <Qd>, <Qn>, <Dm>[0], #<rotate>

</div>

###### Decode for all variants of this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_FCMA) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = if S == ‘1’ then UInt(M::Vm) else UInt(Vm);
    let index : integer = if S == ‘1’ then 0 else UInt(M);
    let esize : integer{} = 16 << UInt(S);
    if !IsFeatureImplemented(FEAT_FP16) && esize == 16 then Undefined(); end;
    let elements : integer = 64 DIV esize;
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vcmla_s_qw_option">​</a> <a href="" id="isa_vcmla_s_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Dd\>  
<a href="" id="isa_vcmla_s_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vcmla_s_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vcmla_s_dm__4">​</a>

For the “A1 128-bit SIMD vector of half-precision floating-point”, “A1 64-bit SIMD vector of half-precision floating-point”, “T1 128-bit SIMD vector of half-precision floating-point”, and “T1 64-bit SIMD vector of half-precision floating-point” variants: is the 64-bit name of the second SIMD&FP source register, encoded in the “Vm” field.

<a href="" id="isa_vcmla_s_m_vm__4">​</a>

For the “A1 128-bit SIMD vector of single-precision floating-point”, “A1 64-bit SIMD vector of single-precision floating-point”, “T1 128-bit SIMD vector of single-precision floating-point”, and “T1 64-bit SIMD vector of single-precision floating-point” variants: is the 64-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<index\>  
<a href="" id="isa_vcmla_s_index__5">​</a>

Is the element index in the range 0 to 1, encoded in the “M” field.

<!-- -->

\<rotate\>  
<a href="" id="isa_vcmla_s_rotate_option__3">​</a>

Is the rotation to be applied to elements in the second SIMD&FP source register, encoded in “rot”:

| **rot** | **\<rotate\>** |
|---------|----------------|
| `00`    | `0`            |
| `01`    | `90`           |
| `10`    | `180`          |
| `11`    | `270`          |

<!-- -->

\<Qd\>  
<a href="" id="isa_vcmla_s_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vcmla_s_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

###### Operation

<div>

    EncodingSpecificOperations();
    CheckAdvSIMDEnabled();
    let fpcr : FPCR_Type = StandardFPCR();
    for r = 0 to regs-1 do
        let operand1 : bits(64) = D(n+r);
        let operand2 : bits(64) = Din(m);
        let operand3 : bits(64) = D(d+r);
        for e = 0 to (elements DIV 2)-1 do
            var element1 : bits(esize);
            var element2 : bits(esize);
            var element3 : bits(esize);
            var element4 : bits(esize);
            case rot of
                when ‘00’ =>
                    element1 = GetElem{esize, 64}(operand2, index*2);
                    element2 = GetElem{esize, 64}(operand1, e*2);
                    element3 = GetElem{esize, 64}(operand2, index*2+1);
                    element4 = GetElem{esize, 64}(operand1, e*2);
                when ‘01’ =>
                    element1 = FPNeg{esize}(GetElem{esize, 64}(operand2, index*2+1), fpcr);
                    element2 = GetElem{esize, 64}(operand1, e*2+1);
                    element3 = GetElem{esize, 64}(operand2, index*2);
                    element4 = GetElem{esize, 64}(operand1, e*2+1);
                when ‘10’ =>
                    element1 = FPNeg{esize}(GetElem{esize, 64}(operand2, index*2), fpcr);
                    element2 = GetElem{esize, 64}(operand1, e*2);
                    element3 = FPNeg{esize}(GetElem{esize, 64}(operand2, index*2+1), fpcr);
                    element4 = GetElem{esize, 64}(operand1, e*2);
                when ‘11’ =>
                    element1 = GetElem{esize, 64}(operand2, index*2+1);
                    element2 = GetElem{esize, 64}(operand1, e*2+1);
                    element3 = FPNeg{esize}(GetElem{esize, 64}(operand2, index*2), fpcr);
                    element4 = GetElem{esize, 64}(operand1, e*2+1);
            end;
            let op3elt_a : bits(esize) = GetElem{esize, 64}(operand3, e*2);
            let op3elt_b : bits(esize) = GetElem{esize, 64}(operand3, e*2+1);
            let result1 : bits(esize) = FPMulAdd{esize}(op3elt_a, element2, element1, fpcr);
            let result2 : bits(esize) = FPMulAdd{esize}(op3elt_b, element4, element3, fpcr);
            D(d+r) = SetElem{64, esize}(D(d+r), e*2, result1);
            D(d+r) = SetElem{64, esize}(D(d+r), e*2+1, result2);
        end;
    end;

</div>
