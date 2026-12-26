##### ​C7.2.348
SQRSHRN, SQRSHRN2

##### C7.2.348 SQRSHRN, SQRSHRN2

Signed saturating rounded shift right narrow (immediate)

This instruction reads each vector element in the source SIMD&FP register, right shifts each result by an immediate value, saturates each shifted result to a value that is half the original width, puts the final result into a vector, and writes the vector to the lower or upper half of the destination SIMD&FP register. All the values in this instruction are signed integer values. The destination vector elements are half as long as the source vector elements. The results are rounded. For truncated results, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-353-SQSHRN--SQSHRN2?lang=en#isa_sqshrn_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-353-SQSHRN--SQSHRN2?lang=en#isa_sqshrn_advsimd">SQSHRN</a>.

The `SQRSHRN` instruction writes the vector to the lower half of the destination register and clears the upper half. The `SQRSHRN2` instruction writes the vector to the upper half of the destination register without affecting the other bits of the register.

If saturation occurs, the cumulative saturation bit <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.QC is set.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-348-SQRSHRN--SQRSHRN2?lang=en#isa_sqrshrn_advsimd_iclass_scalar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-348-SQRSHRN--SQRSHRN2?lang=en#isa_sqrshrn_advsimd_iclass_scalar">Scalar</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-348-SQRSHRN--SQRSHRN2?lang=en#isa_sqrshrn_advsimd_iclass_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-348-SQRSHRN--SQRSHRN2?lang=en#isa_sqrshrn_advsimd_iclass_vector">Vector</a>

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a85b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a85b" />

</div>

###### Encoding

<div>

    SQRSHRN  <Vb><d>, <Va><n>, #<shift>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if immh[3] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << HighestSetBitNZ(immh[2:0]);
    let datasize : integer{} = esize;
    let elements : integer{} = 1;
    let part : integer = 0;
    let shift : integer = 2 * esize - UInt(immh::immb);
    let round : boolean = TRUE;
    let unsigned : boolean = FALSE;

</div>

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abc1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abc1" />

</div>

###### Encoding

<div>

    SQRSHRN{2}  <Vd>.<Tb>, <Vn>.<Ta>, #<shift>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if immh[3] == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << HighestSetBitNZ(immh[2:0]);
    let datasize : integer{} = 64;
    let elements : integer{} = datasize DIV esize;
    let part : integer = UInt(Q);
    let shift : integer = 2 * esize - UInt(immh::immb);
    let round : boolean = TRUE;
    let unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

\<Vb\>  
<a href="" id="isa_sqrshrn_advsimd_vb_option">​</a>

Is the destination width specifier, encoded in “immh”:

| **immh** | **\<Vb\>** |
|----------|------------|
| `0001`   | `B`        |
| `001x`   | `H`        |
| `01xx`   | `S`        |
| `1xxx`   | `RESERVED` |

<!-- -->

\<d\>  
<a href="" id="isa_sqrshrn_advsimd_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Va\>  
<a href="" id="isa_sqrshrn_advsimd_va_option">​</a>

Is the source width specifier, encoded in “immh”:

| **immh** | **\<Va\>** |
|----------|------------|
| `0001`   | `H`        |
| `001x`   | `S`        |
| `01xx`   | `D`        |
| `1xxx`   | `RESERVED` |

<!-- -->

\<n\>  
<a href="" id="isa_sqrshrn_advsimd_n__3">​</a>

Is the number of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<shift\>  
<a href="" id="isa_sqrshrn_advsimd_immh_shift__2">​</a>

For the “Scalar” variant: is the right shift amount, in the range 1 to the destination operand width in bits, encoded in “immh:immb”:

| **immh** | **\<shift\>**          |
|----------|------------------------|
| `0001`   | `16 - UInt(immh:immb)` |
| `001x`   | `32 - UInt(immh:immb)` |
| `01xx`   | `64 - UInt(immh:immb)` |
| `1xxx`   | `RESERVED`             |

<a href="" id="isa_sqrshrn_advsimd_immh_shift__6">​</a>

For the “Vector” variant: is the right shift amount, in the range 1 to the destination element width in bits, encoded in “immh:immb”:

| **immh** | **\<shift\>**          |
|----------|------------------------|
| `0001`   | `16 - UInt(immh:immb)` |
| `001x`   | `32 - UInt(immh:immb)` |
| `01xx`   | `64 - UInt(immh:immb)` |
| `1xxx`   | `RESERVED`             |

<!-- -->

2  
<a href="" id="isa_sqrshrn_advsimd_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_sqrshrn_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_sqrshrn_advsimd_tb_option">​</a>

Is an arrangement specifier, encoded in “immh:Q”:

| **immh** | **Q** | **\<Tb\>** |
|----------|-------|------------|
| `0001`   | `0`   | `8B`       |
| `0001`   | `1`   | `16B`      |
| `001x`   | `0`   | `4H`       |
| `001x`   | `1`   | `8H`       |
| `01xx`   | `0`   | `2S`       |
| `01xx`   | `1`   | `4S`       |
| `1xxx`   | `x`   | `RESERVED` |

<!-- -->

\<Vn\>  
<a href="" id="isa_sqrshrn_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_sqrshrn_advsimd_ta_option">​</a>

Is an arrangement specifier, encoded in “immh”:

| **immh** | **\<Ta\>** |
|----------|------------|
| `0001`   | `8H`       |
| `001x`   | `4S`       |
| `01xx`   | `2D`       |
| `1xxx`   | `RESERVED` |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(datasize*2) = V{datasize*2}(n);
    var result : bits(datasize);
    var sat : boolean;
    for e = 0 to elements-1 do
        let opelt : bits(2*esize) = GetElem{2*esize, datasize*2}(operand, e);
        if unsigned then
            let element : integer = RShr(UInt(opelt), shift, round);
            var res : bits(esize);
            (res, sat) = UnsignedSatQ{esize}(element);
            result = SetElem{datasize, esize}(result, e, res);
        else
            let element : integer = RShr(SInt(opelt), shift, round);
            var res : bits(esize);
            (res, sat) = SignedSatQ{esize}(element);
            result = SetElem{datasize, esize}(result, e, res);
        end;
        if sat then FPSR().QC = ‘1’; end;
    end;
    Vpart{datasize}(d, part) = result;

</div>
