##### ​F6.1.75
VCVTR

##### F6.1.75 VCVTR

Convert floating-point to integer converts a value in a register from floating-point to a 32-bit integer, using the rounding mode specified by the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a> and places the result in a second register.

<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-64-VCVT--between-floating-point-and-fixed-point--floating-point-?lang=en#isa_vcvt_xv">VCVT (between floating-point and fixed-point, floating-point)</a> describes conversions between floating-point and 16-bit integers.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-75-VCVTR?lang=en#isa_vcvtr_iv_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bef?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bef" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(opc2 == '100' && size == '01')`

<div>

    VCVTR{<c>}{<q>}.U32.F16  <Sd>, <Sm>

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(opc2 == '101' && size == '01')`

<div>

    VCVTR{<c>}{<q>}.S32.F16  <Sd>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(opc2 == '100' && size == '10')`

<div>

    VCVTR{<c>}{<q>}.U32.F32  <Sd>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(opc2 == '101' && size == '10')`

<div>

    VCVTR{<c>}{<q>}.S32.F32  <Sd>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(opc2 == '100' && size == '11')`

<div>

    VCVTR{<c>}{<q>}.U32.F64  <Sd>, <Dm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(opc2 == '101' && size == '11')`

<div>

    VCVTR{<c>}{<q>}.S32.F64  <Sd>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if opc2 != ‘000’ && opc2 != ‘10x’ then See(“Related encodings”); end;
    if size == ‘00’ then Undefined(); end;
    if size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if size == ‘01’ && cond != ‘1110’ then UnpredictableProcedure(); end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ && opc2[2] == ‘0’ then UInt(D::Vd) else UInt(Vd::D);
    let m : integer = if size == ‘11’ && opc2[2] == ‘1’ then UInt(M::Vm) else UInt(Vm::M);
    let to_integer : boolean = (opc2[2] == ‘1’);
    let unsigned : boolean = (if to_integer then opc2[0] else op) == ‘0’;
    let zero_rounding : boolean = to_integer && op == ‘1’;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `size == '01' && cond != '1110'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8998a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8998a" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(opc2 == '100' && size == '01')`

<div>

    VCVTR{<c>}{<q>}.U32.F16  <Sd>, <Sm>

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(opc2 == '101' && size == '01')`

<div>

    VCVTR{<c>}{<q>}.S32.F16  <Sd>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(opc2 == '100' && size == '10')`

<div>

    VCVTR{<c>}{<q>}.U32.F32  <Sd>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(opc2 == '101' && size == '10')`

<div>

    VCVTR{<c>}{<q>}.S32.F32  <Sd>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(opc2 == '100' && size == '11')`

<div>

    VCVTR{<c>}{<q>}.U32.F64  <Sd>, <Dm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(opc2 == '101' && size == '11')`

<div>

    VCVTR{<c>}{<q>}.S32.F64  <Sd>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if opc2 != ‘000’ && opc2 != ‘10x’ then See(“Related encodings”); end;
    if size == ‘00’ then Undefined(); end;
    if size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if size == ‘01’ && InITBlock() then UnpredictableProcedure(); end;
    let esize : integer{} = 8 << UInt(size);
    let m : integer = if size == ‘11’ && opc2[2] == ‘1’ then UInt(M::Vm) else UInt(Vm::M);
    let d : integer = if size == ‘11’ && opc2[2] == ‘0’ then UInt(D::Vd) else UInt(Vd::D);
    let to_integer : boolean = (opc2[2] == ‘1’);
    let unsigned : boolean = (if to_integer then opc2[0] else op) == ‘0’;
    let zero_rounding : boolean = to_integer && op == ‘1’;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `size == '01' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-13-Floating-point-data-processing?lang=en#t32_encoding_index_fpdp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-13-Floating-point-data-processing?lang=en#t32_encoding_index_fpdp">Floating-point data-processing</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-17-Floating-point-data-processing?lang=en#a32_encoding_index_fpdp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-17-Floating-point-data-processing?lang=en#a32_encoding_index_fpdp">Floating-point data-processing</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vcvtr_iv_c__5">​</a> <a href="" id="isa_vcvtr_iv_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vcvtr_iv_qw_option">​</a> <a href="" id="isa_vcvtr_iv_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Sd\>  
<a href="" id="isa_vcvtr_iv_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vcvtr_iv_vm_m__2">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Vm:M” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vcvtr_iv_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckVFPEnabled(TRUE);
        let fpcr : FPCR_Type = EffectiveFPCR();
        let rounding : FPRounding = if zero_rounding then FPRounding_ZERO else FPRoundingMode(fpcr);
        if to_integer then
            case esize of
                when 16 =>
                    S(d) = FPToFixed{32, 16}(H(m), 0, unsigned, fpcr, rounding);
                when 32 =>
                    S(d) = FPToFixed{32, 32}(S(m), 0, unsigned, fpcr, rounding);
                when 64 =>
                    S(d) = FPToFixed{32, 64}(D(m), 0, unsigned, fpcr, rounding);
            end;
        else
            case esize of
                when 16 =>
                    H(d) = FixedToFP{16, 32}(S(m), 0, unsigned, fpcr, rounding);
                when 32 =>
                    S(d) = FixedToFP{32, 32}(S(m), 0, unsigned, fpcr, rounding);
                when 64 =>
                    D(d) = FixedToFP{64, 32}(S(m), 0, unsigned, fpcr, rounding);
            end;
        end;
    end;

</div>
