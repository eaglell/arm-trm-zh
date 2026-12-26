##### ​F6.1.179
VQRDMLAH

##### F6.1.179 VQRDMLAH

Vector Saturating Rounding Doubling Multiply Accumulate Returning High Half. This instruction multiplies the vector elements of the first source SIMD&FP register with either the corresponding vector elements of the second source SIMD&FP register or the value of a vector element of the second source SIMD&FP register, without saturating the multiply results, doubles the results, and accumulates the most significant half of the final results with the vector elements of the destination SIMD&FP register. The results are rounded.

If any of the results overflow, they are saturated. The cumulative saturation bit, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>.QC, is set if saturation occurs. For details, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-2-Core-data-types-and-arithmetic-in-AArch32-state?lang=en#beihabgj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-2-Core-data-types-and-arithmetic-in-AArch32-state?lang=en#beihabgj">Pseudocode details of saturation</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-179-VQRDMLAH?lang=en#isa_vqrdmlah_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-179-VQRDMLAH?lang=en#isa_vqrdmlah_iclass_a1">A1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-179-VQRDMLAH?lang=en#isa_vqrdmlah_iclass_a2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-179-VQRDMLAH?lang=en#isa_vqrdmlah_iclass_a2">A2</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-179-VQRDMLAH?lang=en#isa_vqrdmlah_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-179-VQRDMLAH?lang=en#isa_vqrdmlah_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-179-VQRDMLAH?lang=en#isa_vqrdmlah_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-179-VQRDMLAH?lang=en#isa_vqrdmlah_iclass_t2">T2</a>).

###### A1

###### (FEAT_RDM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac06?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac06" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VQRDMLAH{<q>}.<dt>  <Dd>, <Dn>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VQRDMLAH{<q>}.<dt>  <Qd>, <Qn>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_RDM) then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    if size == ‘00’ || size == ‘11’ then Undefined(); end;
    let add : boolean = TRUE;
    let scalar_form : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;
    let index : integer = ARBITRARY : integer;

</div>

###### A2

###### (FEAT_RDM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b124?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b124" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VQRDMLAH{<q>}.<dt>  <Dd>, <Dn>, <Dm[x]>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VQRDMLAH{<q>}.<dt>  <Qd>, <Qn>, <Dm[x]>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_RDM) then Undefined(); end;
    if size == ‘11’ then See(“Related encodings”); end;
    if size == ‘00’ then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let add : boolean = TRUE;
    let scalar_form : boolean = TRUE;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = if size == ‘01’ then UInt(Vm[2:0]) else UInt(Vm);
    let index : integer = if size == ‘01’ then UInt(M::Vm[3]) else UInt(M);
    let regs : integer = if Q == ‘0’ then 1 else 2;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;

</div>

###### T1

###### (FEAT_RDM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1fc?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1fc" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VQRDMLAH{<q>}.<dt>  <Dd>, <Dn>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VQRDMLAH{<q>}.<dt>  <Qd>, <Qn>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_RDM) then Undefined(); end;
    if InITBlock() then UnpredictableProcedure(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    if size == ‘00’ || size == ‘11’ then Undefined(); end;
    let add : boolean = TRUE;
    let scalar_form : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;
    let index : integer = ARBITRARY : integer;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### T2

###### (FEAT_RDM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f09?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f09" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VQRDMLAH{<q>}.<dt>  <Dd>, <Dn>, <Dm[x]>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VQRDMLAH{<q>}.<dt>  <Qd>, <Qn>, <Dm[x]>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_RDM) then Undefined(); end;
    if InITBlock() then UnpredictableProcedure(); end;
    if size == ‘11’ then See(“Related encodings”); end;
    if size == ‘00’ then Undefined(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let add : boolean = TRUE;
    let scalar_form : boolean = TRUE;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let m : integer = if size == ‘01’ then UInt(Vm[2:0]) else UInt(Vm);
    let index : integer = if size == ‘01’ then UInt(M::Vm[3]) else UInt(M);
    let regs : integer = if Q == ‘0’ then 1 else 2;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-8-Advanced-SIMD-data-processing?lang=en#t32_encoding_index_simddp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-8-Advanced-SIMD-data-processing?lang=en#t32_encoding_index_simddp">Advanced SIMD data-processing</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-20-Advanced-SIMD-data-processing?lang=en#a32_encoding_index_advsimddp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-20-Advanced-SIMD-data-processing?lang=en#a32_encoding_index_advsimddp">Advanced SIMD data-processing</a> for the A32 instruction set.

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vqrdmlah_qw_option">​</a> <a href="" id="isa_vqrdmlah_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vqrdmlah_dt_option__14">​</a>

Is the data type for the elements of the operands, encoded in “size”:

| **size** | **\<dt\>** |
|----------|------------|
| `01`     | `S16`      |
| `10`     | `S32`      |

<!-- -->

\<Dd\>  
<a href="" id="isa_vqrdmlah_d_vd__8">​</a>

Is the 64-bit name of the SIMD&FP register holding the accumulate vector, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vqrdmlah_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vqrdmlah_m_vm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vqrdmlah_d_vd__7">​</a>

Is the 128-bit name of the SIMD&FP register holding the accumulate vector, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vqrdmlah_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vqrdmlah_m_vm__5">​</a>

Is the 128-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

<!-- -->

\<Dm\[x\]\>  
<a href="" id="isa_vqrdmlah_dmx__4">​</a>

Is the 64-bit name of the second SIMD&FP source register holding the scalar. If `<dt>` is `S16`, `Dm` is restricted to D0-D7. `Dm` is encoded in “Vm\<2:0\>”, and `x` is encoded in “M:Vm\<3\>”. If `<dt>` is `S32`, `Dm` is restricted to D0-D15. `Dm` is encoded in “Vm”, and `x` is encoded in “M”.

###### Operation

<div>

    EncodingSpecificOperations();
    CheckAdvSIMDEnabled();
    var operand2 : integer;
    let round : boolean = TRUE;
    if scalar_form then
        operand2 = SInt(GetElem{esize, 64}(D(m), index));
    end;
    for r = 0 to regs-1 do
        for e = 0 to elements-1 do
            let operand1 : integer = SInt(GetElem{esize, 64}(D(n+r), e));
            let op3elt : bits(esize) = GetElem{esize, 64}(D(d+r), e);
            let operand3 : integer = SInt(op3elt) << esize;
            if !scalar_form then
                operand2 = SInt(GetElem{esize, 64}(D(m+r), e));
            end;
            let rdmlah : integer = RShr(operand3 + 2*(operand1*operand2), esize, round);
            let (result, sat) : (bits(esize), boolean) = SignedSatQ{esize}(rdmlah);
            let dest : bits(64) = D(d+r);
            D(d+r) = SetElem{64, esize}(dest, e, result);
            if sat then FPSCR().QC = ‘1’; end;
        end;
    end;

</div>
