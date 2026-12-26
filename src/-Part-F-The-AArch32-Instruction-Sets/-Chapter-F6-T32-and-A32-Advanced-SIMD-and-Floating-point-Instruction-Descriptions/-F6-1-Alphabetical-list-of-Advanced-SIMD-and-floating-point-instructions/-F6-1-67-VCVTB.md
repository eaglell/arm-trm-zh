##### ​F6.1.67 VCVTB

##### F6.1.67 VCVTB

Convert to or from a half-precision value in the bottom half of a single-precision register

Convert to or from a half-precision value in the bottom half of a single-precision register does one of the following:

- Converts the half-precision value in the bottom half of a single-precision register to single-precision and writes the result to a single-precision register.
- Converts the half-precision value in the bottom half of a single-precision register to double-precision and writes the result to a double-precision register.
- Converts the single-precision value in a single-precision register to half-precision and writes the result into the bottom half of a single-precision register, preserving the other half of the destination register.
- Converts the double-precision value in a double-precision register to half-precision and writes the result into the bottom half of a single-precision register, preserving the other half of the destination register.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-67-VCVTB?lang=en#isa_vcvtb_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-67-VCVTB?lang=en#isa_vcvtb_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-67-VCVTB?lang=en#isa_vcvtb_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-67-VCVTB?lang=en#isa_vcvtb_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898ce?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898ce" />

</div>

###### Encoding for the Half-precision to single-precision variant

Applies when `(op == '0' && sz == '0')`

<div>

    VCVTB{<c>}{<q>}.F32.F16  <Sd>, <Sm>

</div>

###### Encoding for the Half-precision to double-precision variant

Applies when `(op == '0' && sz == '1')`

<div>

    VCVTB{<c>}{<q>}.F64.F16  <Dd>, <Sm>

</div>

###### Encoding for the Single-precision to half-precision variant

Applies when `(op == '1' && sz == '0')`

<div>

    VCVTB{<c>}{<q>}.F16.F32  <Sd>, <Sm>

</div>

###### Encoding for the Double-precision to half-precision variant

Applies when `(op == '1' && sz == '1')`

<div>

    VCVTB{<c>}{<q>}.F16.F64  <Sd>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = if sz == ‘1’ && op == ‘0’ then UInt(D::Vd) else UInt(Vd::D);
    let m : integer = if sz == ‘1’ && op == ‘1’ then UInt(M::Vm) else UInt(Vm::M);
    let uses_double : boolean = (sz == ‘1’);
    let convert_from_half : boolean = (op == ‘0’);
    let lowbit : integer{} = (if T == ‘1’ then 16 else 0);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6fe?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6fe" />

</div>

###### Encoding for the Half-precision to single-precision variant

Applies when `(op == '0' && sz == '0')`

<div>

    VCVTB{<c>}{<q>}.F32.F16  <Sd>, <Sm>

</div>

###### Encoding for the Half-precision to double-precision variant

Applies when `(op == '0' && sz == '1')`

<div>

    VCVTB{<c>}{<q>}.F64.F16  <Dd>, <Sm>

</div>

###### Encoding for the Single-precision to half-precision variant

Applies when `(op == '1' && sz == '0')`

<div>

    VCVTB{<c>}{<q>}.F16.F32  <Sd>, <Sm>

</div>

###### Encoding for the Double-precision to half-precision variant

Applies when `(op == '1' && sz == '1')`

<div>

    VCVTB{<c>}{<q>}.F16.F64  <Sd>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer = if sz == ‘1’ && op == ‘0’ then UInt(D::Vd) else UInt(Vd::D);
    let m : integer = if sz == ‘1’ && op == ‘1’ then UInt(M::Vm) else UInt(Vm::M);
    let uses_double : boolean = (sz == ‘1’);
    let convert_from_half : boolean = (op == ‘0’);
    let lowbit : integer{} = (if T == ‘1’ then 16 else 0);

</div>

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vcvtb_c__5">​</a> <a href="" id="isa_vcvtb_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vcvtb_qw_option">​</a> <a href="" id="isa_vcvtb_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Sd\>  
<a href="" id="isa_vcvtb_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vcvtb_vm_m__2">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Vm:M” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_vcvtb_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vcvtb_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckVFPEnabled(TRUE);
        var hp : bits(16);
        let fpcr : FPCR_Type = EffectiveFPCR();
        if convert_from_half then
            hp = S(m)[lowbit+15:lowbit];
            if uses_double then
                D(d) = FPConvert{64, 16}(hp, fpcr);
            else
                S(d) = FPConvert{32, 16}(hp, fpcr);
            end;
        else
            if uses_double then
                hp = FPConvert{16, 64}(D(m), fpcr);
            else
                hp = FPConvert{16, 32}(S(m), fpcr);
            end;
            S(d)[lowbit+15:lowbit] = hp;
        end;
    end;

</div>
