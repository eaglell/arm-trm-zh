##### ​F6.1.211
VRINTZ (floating-point)

##### F6.1.211 VRINTZ (floating-point)

Round floating-point to integer towards Zero rounds a floating-point value to an integral floating-point value of the same size, using the Round towards Zero rounding mode. A zero input gives a zero result with the same sign, an infinite input gives an infinite result with the same sign, and a NaN is propagated as for normal arithmetic.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-211-VRINTZ--floating-point-?lang=en#isa_vrintz_vfp_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-211-VRINTZ--floating-point-?lang=en#isa_vrintz_vfp_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-211-VRINTZ--floating-point-?lang=en#isa_vrintz_vfp_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-211-VRINTZ--floating-point-?lang=en#isa_vrintz_vfp_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a6a0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a6a0" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VRINTZ{<c>}{<q>}.F16  <Sd>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VRINTZ{<c>}{<q>}.F32  <Sd>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VRINTZ{<c>}{<q>}.F64  <Dd>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if size == ‘01’ && cond != ‘1110’ then UnpredictableProcedure(); end;
    let zero_rounding : boolean = (op == ‘1’);
    let exact : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fb2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fb2" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VRINTZ{<c>}{<q>}.F16  <Sd>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VRINTZ{<c>}{<q>}.F32  <Sd>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VRINTZ{<c>}{<q>}.F64  <Dd>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if size == ‘01’ && InITBlock()  then UnpredictableProcedure(); end;
    let zero_rounding : boolean = (op == ‘1’);
    let exact : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vrintz_vfp_c__5">​</a> <a href="" id="isa_vrintz_vfp_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vrintz_vfp_qw_option">​</a> <a href="" id="isa_vrintz_vfp_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Sd\>  
<a href="" id="isa_vrintz_vfp_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vrintz_vfp_vm_m__2">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Vm:M” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_vrintz_vfp_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vrintz_vfp_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckVFPEnabled(TRUE);
        let fpcr : FPCR_Type = EffectiveFPCR();
        let rounding : FPRounding = if zero_rounding then FPRounding_ZERO else FPRoundingMode(fpcr);
        case esize of
            when 16 =>
                H(d) = FPRoundInt{16}(H(m), fpcr, rounding, exact);
            when 32 =>
                S(d) = FPRoundInt{32}(S(m), fpcr, rounding, exact);
            when 64 =>
                D(d) = FPRoundInt{64}(D(m), fpcr, rounding, exact);
        end;
    end;

</div>
