##### ​F6.1.156 VNMUL

##### F6.1.156 VNMUL

Vector Negate Multiply multiplies together two floating-point register values, and writes the negation of the result to the destination register.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-156-VNMUL?lang=en#isa_vnmul_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-156-VNMUL?lang=en#isa_vnmul_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-156-VNMUL?lang=en#isa_vnmul_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-156-VNMUL?lang=en#isa_vnmul_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8999b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8999b" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VNMUL{<c>}{<q>}.F16  {<Sd>, }<Sn>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VNMUL{<c>}{<q>}.F32  {<Sd>, }<Sn>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VNMUL{<c>}{<q>}.F64  {<Dd>, }<Dn>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if FPSCR().Len != ‘000’ || FPSCR().Stride != ‘00’ then Undefined(); end;
    if size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if size == ‘01’ && cond != ‘1110’ then UnpredictableProcedure(); end;
    let vtype : VFPNegMul = VFPNegMul_VNMUL;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = if size == ‘11’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);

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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e93?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e93" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VNMUL{<c>}{<q>}.F16  {<Sd>, }<Sn>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VNMUL{<c>}{<q>}.F32  {<Sd>, }<Sn>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VNMUL{<c>}{<q>}.F64  {<Dd>, }<Dn>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if FPSCR().Len != ‘000’ || FPSCR().Stride != ‘00’ then Undefined(); end;
    if size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if size == ‘01’ && InITBlock()  then UnpredictableProcedure(); end;
    let vtype : VFPNegMul = VFPNegMul_VNMUL;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = if size == ‘11’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `size == '01' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vnmul_c__5">​</a> <a href="" id="isa_vnmul_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vnmul_qw_option">​</a> <a href="" id="isa_vnmul_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Sd\>  
<a href="" id="isa_vnmul_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_vnmul_vn_n">​</a>

Is the 32-bit name of the first SIMD&FP source register, encoded in the “Vn:N” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vnmul_vm_m">​</a>

Is the 32-bit name of the second SIMD&FP source register, encoded in the “Vm:M” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_vnmul_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vnmul_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vnmul_m_vm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckVFPEnabled(TRUE);
        let fpcr : FPCR_Type = EffectiveFPCR();
        case esize of
            when 16 =>
                let product16 : bits(16) = FPMul{16}(H(n), H(m), fpcr);
                case vtype of
                    when VFPNegMul_VNMLA =>  H(d) = FPAdd{16}(FPNeg{16}(H(d), fpcr),
                                                              FPNeg{16}(product16, fpcr), fpcr);
                    when VFPNegMul_VNMLS =>  H(d) = FPAdd{16}(FPNeg{16}(H(d), fpcr), product16, fpcr);
                    when VFPNegMul_VNMUL =>  H(d) = FPNeg{16}(product16, fpcr);
                end;
            when 32 =>
                let product32 : bits(32) = FPMul{32}(S(n), S(m), fpcr);
                case vtype of
                    when VFPNegMul_VNMLA =>  S(d) = FPAdd{32}(FPNeg{32}(S(d), fpcr),
                                                              FPNeg{32}(product32, fpcr), fpcr);
                    when VFPNegMul_VNMLS =>  S(d) = FPAdd{32}(FPNeg{32}(S(d), fpcr), product32, fpcr);
                    when VFPNegMul_VNMUL =>  S(d) = FPNeg{32}(product32, fpcr);
                end;
            when 64 =>
                let product64 : bits(64) = FPMul{64}(D(n), D(m), fpcr);
                case vtype of
                    when VFPNegMul_VNMLA =>  D(d) = FPAdd{64}(FPNeg{64}(D(d), fpcr),
                                                              FPNeg{64}(product64, fpcr), fpcr);
                    when VFPNegMul_VNMLS =>  D(d) = FPAdd{64}(FPNeg{64}(D(d), fpcr), product64, fpcr);
                    when VFPNegMul_VNMUL =>  D(d) = FPNeg{64}(product64, fpcr);
                end;
        end;
    end;

</div>
