##### ​F6.1.120 VMINNM

##### F6.1.120 VMINNM

Floating-point Minimum Number

This instruction determines the floating point minimum number.

It handles NaNs in consistence with the IEEE 754-2008 specification. It returns the numerical operand when one operand is numerical and the other is a quiet NaN, but otherwise the result is identical to floating-point `VMIN`.

This instruction is not conditional.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-120-VMINNM?lang=en#isa_vminnm_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-120-VMINNM?lang=en#isa_vminnm_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-120-VMINNM?lang=en#isa_vminnm_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-120-VMINNM?lang=en#isa_vminnm_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-120-VMINNM?lang=en#isa_vminnm_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-120-VMINNM?lang=en#isa_vminnm_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-120-VMINNM?lang=en#isa_vminnm_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-120-VMINNM?lang=en#isa_vminnm_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad06?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad06" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMINNM{<q>}.<dt>  <Dd>, <Dn>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMINNM{<q>}.<dt>  <Qd>, <Qn>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    let maximum : boolean = (op == ‘0’);
    let advsimd : boolean = TRUE;
    let esize : integer{} = 32 >> UInt(sz);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2cd?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2cd" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VMINNM{<q>}.F16  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VMINNM{<q>}.F32  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VMINNM{<q>}.F64  <Dd>, <Dn>, <Dm> // (Cannot be conditional)

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    let advsimd : boolean = FALSE;
    let maximum : boolean = (op == ‘0’);
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = if size == ‘11’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);
    let regs : integer = ARBITRARY : integer;
    let elements : integer = ARBITRARY : integer;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f6c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f6c" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMINNM{<q>}.<dt>  <Dd>, <Dn>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMINNM{<q>}.<dt>  <Qd>, <Qn>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    let maximum : boolean = (op == ‘0’);
    let advsimd : boolean = TRUE;
    let esize : integer{} = 32 >> UInt(sz);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1f6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1f6" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VMINNM{<q>}.F16  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VMINNM{<q>}.F32  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VMINNM{<q>}.F64  <Dd>, <Dn>, <Dm> // (Not permitted in IT block)

</div>

###### Decode for all variants of this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    let advsimd : boolean = FALSE;
    let maximum : boolean = (op == ‘0’);
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = if size == ‘11’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);
    let regs : integer = ARBITRARY : integer;
    let elements : integer = ARBITRARY : integer;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vminnm_qw_option">​</a> <a href="" id="isa_vminnm_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vminnm_dt_option__5">​</a>

Is the data type for the elements of the vectors, encoded in “sz”:

| **sz** | **\<dt\>** |
|--------|------------|
| `0`    | `F32`      |
| `1`    | `F16`      |

<!-- -->

\<Dd\>  
<a href="" id="isa_vminnm_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vminnm_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vminnm_m_vm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vminnm_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vminnm_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vminnm_m_vm__5">​</a>

Is the 128-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

<!-- -->

\<Sd\>  
<a href="" id="isa_vminnm_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_vminnm_vn_n">​</a>

Is the 32-bit name of the first SIMD&FP source register, encoded in the “Vn:N” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vminnm_vm_m">​</a>

Is the 32-bit name of the second SIMD&FP source register, encoded in the “Vm:M” field.

###### Operation

<div>

    EncodingSpecificOperations();
    CheckAdvSIMDOrVFPEnabled(TRUE, advsimd);
    if advsimd then             // Advanced SIMD instruction
        let fpcr : FPCR_Type = StandardFPCR();
        for r = 0 to regs-1 do
            for e = 0 to elements-1 do
                let operand1 : bits(esize) = GetElem{esize, 64}(D(n+r), e);
                let operand2 : bits(esize) = GetElem{esize, 64}(D(m+r), e);
                var dest : bits(64);
                var res : bits(esize);
                if maximum then
                    dest = D(d+r);
                    res = FPMaxNum{esize}(operand1, operand2, fpcr);
                else
                    dest = D(d+r);
                    res = FPMinNum{esize}(operand1, operand2, fpcr);
                end;
                D(d+r) = SetElem{64, esize}(dest, e, res);
            end;
        end;
    else                        // VFP instruction
        let fpcr : FPCR_Type = EffectiveFPCR();
        case esize of
            when 16 =>
                if maximum then
                    H(d) = FPMaxNum{16}(H(n), H(m), fpcr);
                else
                    H(d) = FPMinNum{16}(H(n), H(m), fpcr);
                end;
            when 32 =>
                if maximum then
                    S(d) = FPMaxNum{32}(S(n), S(m), fpcr);
                else
                    S(d) = FPMinNum{32}(S(n), S(m), fpcr);
                end;
            when 64 =>
                if maximum then
                    D(d) = FPMaxNum{64}(D(n), D(m), fpcr);
                else
                    D(d) = FPMinNum{64}(D(n), D(m), fpcr);
                end;
        end;
    end;

</div>
