##### ​F6.1.91 VFMS

##### F6.1.91 VFMS

Vector Fused Multiply Subtract negates the elements of one vector and multiplies them with the corresponding elements of another vector, adds the products to the corresponding elements of the destination vector, and places the results in the destination vector. The instruction does not round the result of the multiply before the addition.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-91-VFMS?lang=en#isa_vfms_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-91-VFMS?lang=en#isa_vfms_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-91-VFMS?lang=en#isa_vfms_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-91-VFMS?lang=en#isa_vfms_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-91-VFMS?lang=en#isa_vfms_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-91-VFMS?lang=en#isa_vfms_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-91-VFMS?lang=en#isa_vfms_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-91-VFMS?lang=en#isa_vfms_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898e8?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898e8" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VFMS{<c>}{<q>}.<dt>  <Dd>, <Dn>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VFMS{<c>}{<q>}.<dt>  <Qd>, <Qn>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    let advsimd : boolean = TRUE;
    let op1_neg : boolean = (op == ‘1’);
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b074?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b074" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VFMS{<c>}{<q>}.F16  <Sd>, <Sn>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VFMS{<c>}{<q>}.F32  <Sd>, <Sn>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VFMS{<c>}{<q>}.F64  <Dd>, <Dn>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if FPSCR().Len != ‘000’ || FPSCR().Stride != ‘00’ then Undefined(); end;
    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if size == ‘01’ && cond != ‘1110’ then UnpredictableProcedure(); end;
    let advsimd : boolean = FALSE;
    let op1_neg : boolean = (op == ‘1’);
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = if size == ‘11’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);
    let floating_point : boolean = ARBITRARY : boolean;
    let regs : integer = ARBITRARY : integer;
    let elements : integer = ARBITRARY : integer;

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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f0c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f0c" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VFMS{<c>}{<q>}.<dt>  <Dd>, <Dn>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VFMS{<c>}{<q>}.<dt>  <Qd>, <Qn>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if sz == ‘1’ && InITBlock() then UnpredictableProcedure(); end;
    let advsimd : boolean = TRUE;
    let op1_neg : boolean = (op == ‘1’);
    let esize : integer{} = 32 >> UInt(sz);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `sz == '1' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a629?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a629" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VFMS{<c>}{<q>}.F16  <Sd>, <Sn>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VFMS{<c>}{<q>}.F32  <Sd>, <Sn>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VFMS{<c>}{<q>}.F64  <Dd>, <Dn>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if FPSCR().Len != ‘000’ || FPSCR().Stride != ‘00’ then Undefined(); end;
    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    if size == ‘01’ && InITBlock()  then UnpredictableProcedure(); end;
    let advsimd : boolean = FALSE;
    let op1_neg : boolean = (op == ‘1’);
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = if size == ‘11’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);
    let floating_point : boolean = ARBITRARY : boolean;
    let regs : integer = ARBITRARY : integer;
    let elements : integer = ARBITRARY : integer;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `size == '01' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vfms_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vfms_c__4">​</a> <a href="" id="isa_vfms_al_option__6">​</a>

For the “A2”, “T1”, and “T2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vfms_qw_option">​</a> <a href="" id="isa_vfms_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vfms_dt_option__5">​</a>

Is the data type for the elements of the vectors, encoded in “sz”:

| **sz** | **\<dt\>** |
|--------|------------|
| `0`    | `F32`      |
| `1`    | `F16`      |

<!-- -->

\<Dd\>  
<a href="" id="isa_vfms_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vfms_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vfms_m_vm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vfms_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vfms_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vfms_m_vm__5">​</a>

Is the 128-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

<!-- -->

\<Sd\>  
<a href="" id="isa_vfms_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_vfms_vn_n">​</a>

Is the 32-bit name of the first SIMD&FP source register, encoded in the “Vn:N” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vfms_vm_m">​</a>

Is the 32-bit name of the second SIMD&FP source register, encoded in the “Vm:M” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDOrVFPEnabled(TRUE, advsimd);
        if advsimd then // Advanced SIMD instruction
            let fpcr : FPCR_Type = StandardFPCR();
            for r = 0 to regs-1 do
                for e = 0 to elements-1 do
                    var op1elt : bits(esize) = GetElem{esize, 64}(D(n+r), e);
                    if op1_neg then op1elt = FPNeg{esize}(op1elt, fpcr); end;
                    let op3elt : bits(esize) = GetElem{esize, 64}(D(d+r), e);
                    let op2elt : bits(esize) = GetElem{esize, 64}(D(m+r), e);
                    let dest : bits(64) = D(d+r);
                    let res : bits(esize) = FPMulAdd{esize}(op3elt, op1elt, op2elt, fpcr);
                    D(d+r) = SetElem{64, esize}(dest, e, res);
                end;
            end;
        else // VFP instruction
            let fpcr : FPCR_Type = EffectiveFPCR();
            case esize of
                when 16 =>
                    let op16 : bits(16) = if op1_neg then FPNeg{16}(H(n), fpcr) else H(n);
                    H(d) = FPMulAdd{16}(H(d), op16, H(m), fpcr);
                when 32 =>
                    let op32 : bits(32) = if op1_neg then FPNeg{32}(S(n), fpcr) else S(n);
                    S(d) = FPMulAdd{32}(S(d), op32, S(m), fpcr);
                when 64 =>
                    let op64 : bits(64) = if op1_neg then FPNeg{64}(D(n), fpcr) else D(n);
                    D(d) = FPMulAdd{64}(D(d), op64, D(m), fpcr);
            end;
        end;
    end;

</div>
