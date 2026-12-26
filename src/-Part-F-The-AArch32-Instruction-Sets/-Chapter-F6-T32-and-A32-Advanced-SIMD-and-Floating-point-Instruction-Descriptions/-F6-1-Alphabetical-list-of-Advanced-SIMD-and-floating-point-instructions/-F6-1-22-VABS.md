##### ​F6.1.22 VABS

##### F6.1.22 VABS

Vector Absolute takes the absolute value of each element in a vector, and places the results in a second vector. The floating-point version only clears the sign bit.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-54-FPEXC--Floating-Point-Exception-Control-register?lang=en#reg_aarch32_fpexc">FPEXC</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-22-VABS?lang=en#isa_vabs_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af99?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af99" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VABS{<c>}{<q>}.<dt>  <Dd>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VABS{<c>}{<q>}.<dt>  <Qd>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then Undefined(); end;
    if F == ‘1’ && size == ‘00’ then Undefined(); end;
    if F == ‘1’ && size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    let advsimd : boolean = TRUE;
    let floating_point : boolean = (F == ‘1’);
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### A2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa6e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa6e" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VABS{<c>}{<q>}.F16  <Sd>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VABS{<c>}{<q>}.F32  <Sd>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VABS{<c>}{<q>}.F64  <Dd>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if FPSCR().Len != ‘000’ || FPSCR().Stride != ‘00’ then Undefined(); end;
    if size == ‘00’ then Undefined(); end;
    if size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if size == ‘01’ && cond != ‘1110’ then UnpredictableProcedure(); end;
    let advsimd : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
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

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a485?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a485" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VABS{<c>}{<q>}.<dt>  <Dd>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VABS{<c>}{<q>}.<dt>  <Qd>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then Undefined(); end;
    if F == ‘1’ && size == ‘00’ then Undefined(); end;
    if F == ‘1’ && size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if F == ‘1’ && size == ‘01’ && InITBlock() then UnpredictableProcedure(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    let advsimd : boolean = TRUE;
    let floating_point : boolean = (F == ‘1’);
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `F == '1' && size == '01' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac5c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac5c" />

</div>

###### Encoding for the Half-precision scalar variant

(FEAT_FP16) Applies when `(size == '01')`

<div>

    VABS{<c>}{<q>}.F16  <Sd>, <Sm>

</div>

###### Encoding for the Single-precision scalar variant

Applies when `(size == '10')`

<div>

    VABS{<c>}{<q>}.F32  <Sd>, <Sm>

</div>

###### Encoding for the Double-precision scalar variant

Applies when `(size == '11')`

<div>

    VABS{<c>}{<q>}.F64  <Dd>, <Dm>

</div>

###### Decode for all variants of this encoding

<div>

    if FPSCR().Len != ‘000’ || FPSCR().Stride != ‘00’ then Undefined(); end;
    if size == ‘00’ then Undefined(); end;
    if size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then Undefined(); end;
    if size == ‘01’ && InITBlock()  then UnpredictableProcedure(); end;
    let advsimd : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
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
<a href="" id="isa_vabs_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vabs_c__4">​</a> <a href="" id="isa_vabs_al_option__6">​</a>

For the “A2”, “T1”, and “T2” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vabs_qw_option">​</a> <a href="" id="isa_vabs_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vabs_dt_option__30">​</a>

Is the data type for the elements of the vectors, encoded in “F:size”:

| **F** | **size** | **\<dt\>** |
|-------|----------|------------|
| `0`   | `00`     | `S8`       |
| `0`   | `01`     | `S16`      |
| `0`   | `10`     | `S32`      |
| `1`   | `01`     | `F16`      |
| `1`   | `10`     | `F32`      |

<!-- -->

\<Dd\>  
<a href="" id="isa_vabs_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vabs_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vabs_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vabs_m_vm__8">​</a>

Is the 128-bit name of the SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

<!-- -->

\<Sd\>  
<a href="" id="isa_vabs_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vabs_vm_m__2">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Vm:M” field.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDOrVFPEnabled(TRUE, advsimd);
        if advsimd then  // Advanced SIMD instruction
            let fpcr : FPCR_Type = StandardFPCR();
            for r = 0 to regs-1 do
                for e = 0 to elements-1 do
                    var dest : bits(64);
                    var res : bits(esize);
                    if floating_point then
                        let op2elt : bits(esize) = GetElem{esize, 64}(D(m+r), e);
                        dest = D(d+r);
                        res = FPAbs{esize}(op2elt, fpcr);
                    else
                        let op2elt : bits(esize) = GetElem{esize, 64}(D(m+r), e);
                        let result : integer = Abs(SInt(op2elt));
                        dest = D(d+r);
                        res = result[esize-1:0];
                    end;
                    D(d+r) = SetElem{64, esize}(dest, e, res);
                end;
            end;
        else             // VFP instruction
            let fpcr : FPCR_Type = EffectiveFPCR();
            case esize of
                when 16 => H(d) = FPAbs{16}(H(m), fpcr);
                when 32 => S(d) = FPAbs{32}(S(m), fpcr);
                when 64 => D(d) = FPAbs{64}(D(m), fpcr);
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
