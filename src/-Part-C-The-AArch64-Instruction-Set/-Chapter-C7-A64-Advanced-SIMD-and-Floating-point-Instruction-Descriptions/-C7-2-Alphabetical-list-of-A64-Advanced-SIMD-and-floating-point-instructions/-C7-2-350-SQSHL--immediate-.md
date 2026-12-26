##### ​C7.2.350
SQSHL (immediate)

##### C7.2.350 SQSHL (immediate)

Signed saturating shift left (immediate)

This instruction reads each vector element in the source SIMD&FP register, shifts each result by an immediate value, places the final result in a vector, and writes the vector to the destination SIMD&FP register. The results are truncated. For rounded results, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-438-UQRSHL?lang=en#isa_uqrshl_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-438-UQRSHL?lang=en#isa_uqrshl_advsimd">UQRSHL</a>.

If overflow occurs with any of the results, those results are saturated. If saturation occurs, the cumulative saturation bit <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.QC is set.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-350-SQSHL--immediate-?lang=en#isa_sqshl_advsimd_imm_iclass_scalar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-350-SQSHL--immediate-?lang=en#isa_sqshl_advsimd_imm_iclass_scalar">Scalar</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-350-SQSHL--immediate-?lang=en#isa_sqshl_advsimd_imm_iclass_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-350-SQSHL--immediate-?lang=en#isa_sqshl_advsimd_imm_iclass_vector">Vector</a>

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f81?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f81" />

</div>

###### Encoding

<div>

    SQSHL  <V><d>, <V><n>, #<shift>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << HighestSetBitNZ(immh);
    let datasize : integer{} = esize;
    let elements : integer{} = 1;
    let shift : integer = UInt(immh::immb) - esize;
    let src_unsigned : boolean = FALSE;
    let dst_unsigned : boolean = FALSE;

</div>

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b89?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b89" />

</div>

###### Encoding

<div>

    SQSHL  <Vd>.<T>, <Vn>.<T>, #<shift>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if immh[3]::Q == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << HighestSetBitNZ(immh);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let shift : integer = UInt(immh::immb) - esize;
    let src_unsigned : boolean = FALSE;
    let dst_unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_sqshl_advsimd_imm_v_option__5">​</a>

Is a width specifier, encoded in “immh”:

| **immh** | **\<V\>** |
|----------|-----------|
| `0001`   | `B`       |
| `001x`   | `H`       |
| `01xx`   | `S`       |
| `1xxx`   | `D`       |

<!-- -->

\<d\>  
<a href="" id="isa_sqshl_advsimd_imm_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<n\>  
<a href="" id="isa_sqshl_advsimd_imm_n__3">​</a>

Is the number of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<shift\>  
<a href="" id="isa_sqshl_advsimd_imm_immh_shift">​</a>

For the “Scalar” variant: is the left shift amount, in the range 0 to the operand width in bits minus 1, encoded in “immh:immb”:

| **immh** | **\<shift\>**          |
|----------|------------------------|
| `0001`   | `UInt(immh:immb) - 8`  |
| `001x`   | `UInt(immh:immb) - 16` |
| `01xx`   | `UInt(immh:immb) - 32` |
| `1xxx`   | `UInt(immh:immb) - 64` |

<a href="" id="isa_sqshl_advsimd_imm_immh_shift__5">​</a>

For the “Vector” variant: is the left shift amount, in the range 0 to the element width in bits minus 1, encoded in “immh:immb”:

| **immh** | **\<shift\>**          |
|----------|------------------------|
| `0001`   | `UInt(immh:immb) - 8`  |
| `001x`   | `UInt(immh:immb) - 16` |
| `01xx`   | `UInt(immh:immb) - 32` |
| `1xxx`   | `UInt(immh:immb) - 64` |

<!-- -->

\<Vd\>  
<a href="" id="isa_sqshl_advsimd_imm_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqshl_advsimd_imm_t_option__15">​</a>

Is an arrangement specifier, encoded in “immh:Q”:

| **immh** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `0001`   | `0`   | `8B`       |
| `0001`   | `1`   | `16B`      |
| `001x`   | `0`   | `4H`       |
| `001x`   | `1`   | `8H`       |
| `01xx`   | `0`   | `2S`       |
| `01xx`   | `1`   | `4S`       |
| `1xxx`   | `0`   | `RESERVED` |
| `1xxx`   | `1`   | `2D`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_sqshl_advsimd_imm_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(datasize) = V{datasize}(n);
    var result : bits(datasize);
    var sat : boolean;
    for e = 0 to elements-1 do
        let opelt : bits(esize) = GetElem{esize, datasize}(operand, e);
        let element : integer = if src_unsigned then UInt(opelt) else SInt(opelt);
        var res : bits(esize);
        (res, sat) = SatQ{esize}(element << shift, dst_unsigned);
        result = SetElem{datasize, esize}(result, e, res);
        if sat then FPSR().QC = ‘1’; end;
    end;
    V{datasize}(d) = result;

</div>
