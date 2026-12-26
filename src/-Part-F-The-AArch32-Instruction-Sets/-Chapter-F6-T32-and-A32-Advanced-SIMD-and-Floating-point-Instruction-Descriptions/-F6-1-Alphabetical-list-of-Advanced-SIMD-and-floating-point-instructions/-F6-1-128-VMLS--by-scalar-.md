##### ​F6.1.128 VMLS (by scalar)

##### F6.1.128 VMLS (by scalar)

Vector Multiply Subtract (by scalar)

Vector Multiply Subtract multiplies elements of a vector by a scalar, and either subtracts the products from corresponding elements of the destination vector.

For more information about scalars, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-9-Advanced-SIMD-scalars?lang=en#cjaibjhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-9-Advanced-SIMD-scalars?lang=en#cjaibjhd">Advanced SIMD scalars</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-128-VMLS--by-scalar-?lang=en#isa_vmls_s_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-128-VMLS--by-scalar-?lang=en#isa_vmls_s_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-128-VMLS--by-scalar-?lang=en#isa_vmls_s_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-128-VMLS--by-scalar-?lang=en#isa_vmls_s_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d2b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d2b" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMLS{<c>}{<q>}.<dt>  <Dd>, <Dn>, <Dm[x]>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMLS{<c>}{<q>}.<dt>  <Qd>, <Qn>, <Dm[x]>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then See(“Related encodings”); end;
    if size == ‘00’ || (F == ‘1’ && size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then
        Undefined();
    end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let unsigned : boolean = FALSE;  // “Don’t care” value: TRUE produces same functionality
    let add : boolean = (op == ‘0’);
    let floating_point : boolean = (F == ‘1’);
    let long_destination : boolean = FALSE;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let regs : integer = if Q == ‘0’ then 1 else 2;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let m : integer = if size == ‘01’ then UInt(Vm[2:0]) else UInt(Vm);
    let index : integer = if size == ‘01’ then UInt(M::Vm[3]) else UInt(M);

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899ce?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899ce" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VMLS{<c>}{<q>}.<dt>  <Dd>, <Dn>, <Dm[x]>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VMLS{<c>}{<q>}.<dt>  <Qd>, <Qn>, <Dm[x]>

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘11’ then See(“Related encodings”); end;
    if size == ‘00’ || (F == ‘1’ && size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then
        Undefined();
    end;
    if F == ‘1’ && size == ‘01’ && InITBlock() then UnpredictableProcedure(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vn[0] == ‘1’) then Undefined(); end;
    let unsigned : boolean = FALSE;  // “Don’t care” value: TRUE produces same functionality
    let add : boolean = (op == ‘0’);
    let floating_point : boolean = (F == ‘1’);
    let long_destination : boolean = FALSE;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let regs : integer = if Q == ‘0’ then 1 else 2;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let m : integer = if size == ‘01’ then UInt(Vm[2:0]) else UInt(Vm);
    let index : integer = if size == ‘01’ then UInt(M::Vm[3]) else UInt(M);

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `F == '1' && size == '01' && InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-8-Advanced-SIMD-data-processing?lang=en#t32_encoding_index_simddp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-8-Advanced-SIMD-data-processing?lang=en#t32_encoding_index_simddp">Advanced SIMD data-processing</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-20-Advanced-SIMD-data-processing?lang=en#a32_encoding_index_advsimddp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-20-Advanced-SIMD-data-processing?lang=en#a32_encoding_index_advsimddp">Advanced SIMD data-processing</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vmls_s_al_option__3">​</a>

For the “A1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vmls_s_al_option__6">​</a>

For the “T1” variants: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vmls_s_qw_option">​</a> <a href="" id="isa_vmls_s_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vmls_s_dt_option__21">​</a>

Is the data type for the scalar and the elements of the operand vector, encoded in “F:size”:

| **F** | **size** | **\<dt\>** |
|-------|----------|------------|
| `0`   | `01`     | `I16`      |
| `0`   | `10`     | `I32`      |
| `1`   | `01`     | `F16`      |
| `1`   | `10`     | `F32`      |

<!-- -->

\<Dd\>  
<a href="" id="isa_vmls_s_d_vd__8">​</a>

Is the 64-bit name of the SIMD&FP register holding the accumulate vector, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vmls_s_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\[x\]\>  
<a href="" id="isa_vmls_s_dmx__2">​</a>

Is the 64-bit name of the second SIMD&FP source register holding the scalar. If `<dt>` is `I16` or `F16`, `Dm` is restricted to D0-D7. `Dm` is encoded in “Vm\<2:0\>”, and `x` is encoded in “M:Vm\<3\>”. If `<dt>` is `I32` or `F32`, `Dm` is restricted to D0-D15. `Dm` is encoded in “Vm”, and `x` is encoded in “M”.

<!-- -->

\<Qd\>  
<a href="" id="isa_vmls_s_d_vd__7">​</a>

Is the 128-bit name of the SIMD&FP register holding the accumulate vector, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qn\>  
<a href="" id="isa_vmls_s_n_vn__2">​</a>

Is the 128-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field as \<Qn\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        CheckAdvSIMDEnabled();
        let fpcr : FPCR_Type = StandardFPCR();
        let op2elt : bits(esize) = GetElem{esize, 64}(Din(m), index);
        for r = 0 to regs-1 do
            for e = 0 to elements-1 do
                let op1elt : bits(esize) = GetElem{esize, 64}(Din(n+r), e);
                if floating_point then
                    let fp_addend : bits(esize) = (if add then FPMul{esize}(op1elt, op2elt, fpcr)
                                                      else FPNeg{esize}(FPMul{esize}(op1elt, op2elt,
                                                                                     fpcr),
                                                                        fpcr));
                    let op3elt : bits(esize) = GetElem{esize, 64}(Din(d+r), e);
                    let dest : bits(64) = D(d+r);
                    let res : bits(esize) = FPAdd{esize}(op3elt, fp_addend, fpcr);
                    D(d+r) = SetElem{64, esize}(dest, e, res);
                else
                    let element1 : integer = if unsigned then UInt(op1elt) else SInt(op1elt);
                    let element2 : integer = if unsigned then UInt(op2elt) else SInt(op2elt);
                    let addend : integer = if add then element1*element2 else -element1*element2;
                    if long_destination then
                        let element3 : bits(2*esize) = GetElem{2*esize, 128}(Qin(d>>1), e);
                        let dest : bits(128) = Q(d>>1);
                        Q(d>>1) = SetElem{128, 2*esize}(dest, e, element3 + addend);
                    else
                        let element3 : bits(esize) = GetElem{esize, 64}(Din(d+r), e);
                        let dest : bits(64) = D(d+r);
                        D(d+r) = SetElem{64, esize}(dest, e, element3 + addend);
                    end;
                end;
            end;
        end;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
