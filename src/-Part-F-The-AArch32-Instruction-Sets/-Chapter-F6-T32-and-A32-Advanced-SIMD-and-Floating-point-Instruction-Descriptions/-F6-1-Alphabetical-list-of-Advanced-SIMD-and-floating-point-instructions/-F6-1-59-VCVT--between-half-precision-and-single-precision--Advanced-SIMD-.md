##### ​F6.1.59 VCVT
(between half-precision and single-precision, Advanced SIMD)

##### F6.1.59 VCVT (between half-precision and single-precision, Advanced SIMD)

Vector Convert between half-precision and single-precision converts each element in a vector from single-precision to half-precision floating-point, or from half-precision to single-precision, and places the results in a second vector.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-59-VCVT--between-half-precision-and-single-precision--Advanced-SIMD-?lang=en#isa_vcvt_hs_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-59-VCVT--between-half-precision-and-single-precision--Advanced-SIMD-?lang=en#isa_vcvt_hs_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-59-VCVT--between-half-precision-and-single-precision--Advanced-SIMD-?lang=en#isa_vcvt_hs_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-59-VCVT--between-half-precision-and-single-precision--Advanced-SIMD-?lang=en#isa_vcvt_hs_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab92?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab92" />

</div>

###### Encoding for the Half-precision to single-precision variant

Applies when `(op == '1')`

<div>

    VCVT{<c>}{<q>}.F32.F16  <Qd>, <Dm>

</div>

###### Encoding for the Single-precision to half-precision variant

Applies when `(op == '0')`

<div>

    VCVT{<c>}{<q>}.F16.F32  <Dd>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if size != ‘01’ then Undefined(); end;
    if op == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    if op == ‘0’ && Vm[0] == ‘1’ then Undefined(); end;
    let half_to_single : boolean = (op == ‘1’);
    let esize : integer{} = 16;
    let elements : integer = 4;
    let m : integer = UInt(M::Vm);
    let d : integer = UInt(D::Vd);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89859?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89859" />

</div>

###### Encoding for the Half-precision to single-precision variant

Applies when `(op == '1')`

<div>

    VCVT{<c>}{<q>}.F32.F16  <Qd>, <Dm>

</div>

###### Encoding for the Single-precision to half-precision variant

Applies when `(op == '0')`

<div>

    VCVT{<c>}{<q>}.F16.F32  <Dd>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if size != ‘01’ then Undefined(); end;
    if op == ‘1’ && Vd[0] == ‘1’ then Undefined(); end;
    if op == ‘0’ && Vm[0] == ‘1’ then Undefined(); end;
    let half_to_single : boolean = (op == ‘1’);
    let esize : integer{} = 16;
    let elements : integer = 4;
    let m : integer = UInt(M::Vm);
    let d : integer = UInt(D::Vd);

</div>

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vcvt_hs_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vcvt_hs_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vcvt_hs_qw_option">​</a> <a href="" id="isa_vcvt_hs_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Qd\>  
<a href="" id="isa_vcvt_hs_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Dm\>  
<a href="" id="isa_vcvt_hs_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_vcvt_hs_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Qm\>  
<a href="" id="isa_vcvt_hs_m_vm__8">​</a>

Is the 128-bit name of the SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        let fpcr : FPCR_Type = StandardFPCR();
        for e = 0 to elements-1 do
            if half_to_single then
                let op2elt : bits(16) = GetElem{16, 64}(Din(m), e);
                let dest : bits(128) = Q(d>>1);
                let res : bits(32) = FPConvert{32, 16}(op2elt, fpcr);
                Q(d>>1) = SetElem{128, 32}(dest, e, res);
            else
                let op2elt : bits(32) = GetElem{32, 128}(Qin(m>>1), e);
                let dest : bits(64) = D(d);
                let res : bits(16) = FPConvert{16, 32}(op2elt, fpcr);
                D(d) = SetElem{64, 16}(dest, e, res);
            end;
        end;
    end;

</div>
