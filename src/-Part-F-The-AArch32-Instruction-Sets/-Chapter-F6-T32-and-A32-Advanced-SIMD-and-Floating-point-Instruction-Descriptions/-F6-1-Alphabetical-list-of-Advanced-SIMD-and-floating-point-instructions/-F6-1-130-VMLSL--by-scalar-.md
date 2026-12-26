##### ​F6.1.130 VMLSL
(by scalar)

##### F6.1.130 VMLSL (by scalar)

Vector Multiply Subtract Long (by scalar)

Vector Multiply Subtract Long multiplies elements of a vector by a scalar, and subtracts the products from corresponding elements of the destination vector. The destination vector elements are twice as long as the elements that are multiplied.

For more information about scalars, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-9-Advanced-SIMD-scalars?lang=en#cjaibjhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-9-Additional-information-about-Advanced-SIMD-and-floating-point-instructions/-F1-9-9-Advanced-SIMD-scalars?lang=en#cjaibjhd">Advanced SIMD scalars</a>.

Depending on settings in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-33-CPACR--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch32_cpacr">CPACR</a>, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-120-NSACR--Non-Secure-Access-Control-Register?lang=en#reg_aarch32_nsacr">NSACR</a>, and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-64-HCPTR--Hyp-Architectural-Feature-Trap-Register?lang=en#reg_aarch32_hcptr">HCPTR</a> registers, and the Security state and PE mode in which the instruction is executed, an attempt to execute the instruction might be <span class="small">UNDEFINED</span>, or trapped to Hyp mode. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-130-VMLSL--by-scalar-?lang=en#isa_vmlsl_s_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-130-VMLSL--by-scalar-?lang=en#isa_vmlsl_s_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-130-VMLSL--by-scalar-?lang=en#isa_vmlsl_s_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-130-VMLSL--by-scalar-?lang=en#isa_vmlsl_s_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8add6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8add6" />

</div>

###### Encoding

<div>

    VMLSL{<c>}{<q>}.<dt>  <Qd>, <Dn>, <Dm[x]>

</div>

###### Decode for this encoding

<div>

    if size == ‘11’ then See(“Related encodings”); end;
    if size == ‘00’ || Vd[0] == ‘1’ then Undefined(); end;
    let unsigned : boolean = (U == ‘1’);
    let add : boolean = (op == ‘0’);
    let floating_point : boolean = FALSE;
    let long_destination : boolean = TRUE;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let regs : integer = 1;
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b039?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b039" />

</div>

###### Encoding

<div>

    VMLSL{<c>}{<q>}.<dt>  <Qd>, <Dn>, <Dm[x]>

</div>

###### Decode for this encoding

<div>

    if size == ‘11’ then See(“Related encodings”); end;
    if size == ‘00’ || Vd[0] == ‘1’ then Undefined(); end;
    let unsigned : boolean = (U == ‘1’);
    let add : boolean = (op == ‘0’);
    let floating_point : boolean = FALSE;
    let long_destination : boolean = TRUE;
    let d : integer = UInt(D::Vd);
    let n : integer = UInt(N::Vn);
    let regs : integer = 1;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let m : integer = if size == ‘01’ then UInt(Vm[2:0]) else UInt(Vm);
    let index : integer = if size == ‘01’ then UInt(M::Vm[3]) else UInt(M);

</div>

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-8-Advanced-SIMD-data-processing?lang=en#t32_encoding_index_simddp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-8-Advanced-SIMD-data-processing?lang=en#t32_encoding_index_simddp">Advanced SIMD data-processing</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-20-Advanced-SIMD-data-processing?lang=en#a32_encoding_index_advsimddp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-20-Advanced-SIMD-data-processing?lang=en#a32_encoding_index_advsimddp">Advanced SIMD data-processing</a> for the A32 instruction set.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_vmlsl_s_al_option__3">​</a>

For the “A1” variant: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>. This encoding must be unconditional.

<a href="" id="isa_vmlsl_s_al_option__6">​</a>

For the “T1” variant: see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_vmlsl_s_qw_option">​</a> <a href="" id="isa_vmlsl_s_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vmlsl_s_dt_option__22">​</a>

Is the data type for the scalar and the elements of the operand vector, encoded in “U:size”:

| **U** | **size** | **\<dt\>** |
|-------|----------|------------|
| `0`   | `01`     | `S16`      |
| `0`   | `10`     | `S32`      |
| `1`   | `01`     | `U16`      |
| `1`   | `10`     | `U32`      |

<!-- -->

\<Qd\>  
<a href="" id="isa_vmlsl_s_d_vd__7">​</a>

Is the 128-bit name of the SIMD&FP register holding the accumulate vector, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Dn\>  
<a href="" id="isa_vmlsl_s_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\[x\]\>  
<a href="" id="isa_vmlsl_s_dmx__3">​</a>

Is the 64-bit name of the second SIMD&FP source register holding the scalar. If `<dt>` is `S16` or `U16`, `Dm` is restricted to D0-D7. `Dm` is encoded in “Vm\<2:0\>”, and `x` is encoded in “M:Vm\<3\>”. If `<dt>` is `S32` or `U32`, `Dm` is restricted to D0-D15. `Dm` is encoded in “Vm”, and `x` is encoded in “M”.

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
