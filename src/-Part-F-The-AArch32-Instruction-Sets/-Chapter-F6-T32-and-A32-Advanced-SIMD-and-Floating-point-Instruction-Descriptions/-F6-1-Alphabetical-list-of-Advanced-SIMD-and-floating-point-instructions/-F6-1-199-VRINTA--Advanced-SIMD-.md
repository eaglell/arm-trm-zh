##### ​F6.1.199
VRINTA (Advanced SIMD)

##### F6.1.199 VRINTA (Advanced SIMD)

Vector Round floating-point to integer towards Nearest with Ties to Away

Vector Round floating-point to integer towards Nearest with Ties to Away rounds a vector of floating-point values to integral floating-point values of the same size using the Round to Nearest with Ties to Away rounding mode. A zero input gives a zero result with the same sign, an infinite input gives an infinite result with the same sign, and a NaN is propagated as for normal arithmetic.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-199-VRINTA--Advanced-SIMD-?lang=en#isa_vrinta_asimd_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-199-VRINTA--Advanced-SIMD-?lang=en#isa_vrinta_asimd_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-199-VRINTA--Advanced-SIMD-?lang=en#isa_vrinta_asimd_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-199-VRINTA--Advanced-SIMD-?lang=en#isa_vrinta_asimd_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a665?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a665" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VRINTA{<q>}.<dt>  <Dd>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VRINTA{<q>}.<dt>  <Qd>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if op[2] != op[0] then See(“Related encodings”); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    if (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) || size IN {‘00’, ‘11’} then Undefined(); end;
    // Rounding encoded differently from other VCVT and VRINT instructions
    let rounding : FPRounding = FPDecodeRM(op[2]::NOT(op[1]));
    let exact : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abac?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abac" />

</div>

###### Encoding for the 64-bit SIMD vector variant

Applies when `(Q == '0')`

<div>

    VRINTA{<q>}.<dt>  <Dd>, <Dm>

</div>

###### Encoding for the 128-bit SIMD vector variant

Applies when `(Q == '1')`

<div>

    VRINTA{<q>}.<dt>  <Qd>, <Qm>

</div>

###### Decode for all variants of this encoding

<div>

    if op[2] != op[0] then See(“Related encodings”); end;
    if InITBlock() then UnpredictableProcedure(); end;
    if Q == ‘1’ && (Vd[0] == ‘1’ || Vm[0] == ‘1’) then Undefined(); end;
    if (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) || size IN {‘00’, ‘11’} then Undefined(); end;
    // Rounding encoded differently from other VCVT and VRINT instructions
    let rounding : FPRounding = FPDecodeRM(op[2]::NOT(op[1]));
    let exact : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let elements : integer = 64 DIV esize;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);
    let regs : integer = if Q == ‘0’ then 1 else 2;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

Related encodings: See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-9-Advanced-SIMD-two-registers--or-three-registers-of-different-lengths?lang=en#t32_encoding_index_simd_2r_misc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-9-Advanced-SIMD-two-registers--or-three-registers-of-different-lengths?lang=en#t32_encoding_index_simd_2r_misc">Advanced SIMD two registers misc</a> for the T32 instruction set, or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-21-Advanced-SIMD-two-registers--or-three-registers-of-different-lengths?lang=en#a32_encoding_index_simd2reg_misc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding/-F4-1-A32-instruction-set-encoding/-F4-1-21-Advanced-SIMD-two-registers--or-three-registers-of-different-lengths?lang=en#a32_encoding_index_simd2reg_misc">Advanced SIMD two registers misc</a> for the A32 instruction set.

###### Assembler Symbols

\<q\>  
<a href="" id="isa_vrinta_asimd_qw_option">​</a> <a href="" id="isa_vrinta_asimd_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<dt\>  
<a href="" id="isa_vrinta_asimd_dt_option__39">​</a>

Is the data type for the elements of the vectors, encoded in “size”:

| **size** | **\<dt\>** |
|----------|------------|
| `01`     | `F16`      |
| `10`     | `F32`      |

<!-- -->

\<Dd\>  
<a href="" id="isa_vrinta_asimd_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vrinta_asimd_m_vm__2">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “M:Vm” field.

<!-- -->

\<Qd\>  
<a href="" id="isa_vrinta_asimd_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_vrinta_asimd_m_vm__8">​</a>

Is the 128-bit name of the SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    EncodingSpecificOperations();
    CheckAdvSIMDEnabled();
    let fpcr : FPCR_Type = StandardFPCR();
    for r = 0 to regs-1 do
        for e = 0 to elements-1 do
            let operand1 : bits(esize) = GetElem{esize, 64}(D(m+r), e);
            let result : bits(esize) = FPRoundInt{esize}(operand1, fpcr, rounding, exact);
            let dest : bits(64) = D(d+r);
            D(d+r) = SetElem{64, esize}(dest, e, result);
        end;
    end;

</div>
