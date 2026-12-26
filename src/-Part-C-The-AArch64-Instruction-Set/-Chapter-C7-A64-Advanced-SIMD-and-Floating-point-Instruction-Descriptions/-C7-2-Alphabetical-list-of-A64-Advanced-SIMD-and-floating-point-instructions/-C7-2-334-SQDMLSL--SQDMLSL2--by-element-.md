##### ​C7.2.334
SQDMLSL, SQDMLSL2 (by element)

##### C7.2.334 SQDMLSL, SQDMLSL2 (by element)

Signed saturating doubling multiply-subtract long (by element)

This instruction multiplies each vector element in the lower or upper half of the first source SIMD&FP register by the specified vector element of the second source SIMD&FP register, doubles the results, and subtracts the final results from the vector elements of the destination SIMD&FP register. The destination vector elements are twice as long as the elements that are multiplied. All the values in this instruction are signed integer values.

If overflow occurs with any of the results, those results are saturated. If saturation occurs, the cumulative saturation bit <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.QC is set.

The `SQDMLSL` instruction extracts vector elements from the lower half of the first source register. The `SQDMLSL2` instruction extracts vector elements from the upper half of the first source register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-334-SQDMLSL--SQDMLSL2--by-element-?lang=en#isa_sqdmlsl_advsimd_elt_iclass_scalar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-334-SQDMLSL--SQDMLSL2--by-element-?lang=en#isa_sqdmlsl_advsimd_elt_iclass_scalar">Scalar</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-334-SQDMLSL--SQDMLSL2--by-element-?lang=en#isa_sqdmlsl_advsimd_elt_iclass_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-334-SQDMLSL--SQDMLSL2--by-element-?lang=en#isa_sqdmlsl_advsimd_elt_iclass_vector">Vector</a>

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cdb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cdb" />

</div>

###### Encoding

<div>

    SQDMLSL  <Va><d>, <Vb><n>, V<m>.<Ts>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let idxdsize : integer{} = 64 << UInt(H);
    var index : integer;
    var Rmhi : bit;
    case size of
        when ‘01’ => index = UInt(H::L::M); Rmhi = ‘0’;
        when ‘10’ => index = UInt(H::L); Rmhi = M;
        otherwise => EndOfDecode(Decode_UNDEF);
    end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rmhi::Rm);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = esize;
    let elements : integer{} = 1;
    let part : integer = 0;

</div>

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1c3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1c3" />

</div>

###### Encoding

<div>

    SQDMLSL{2}  <Vd>.<Ta>, <Vn>.<Tb>, V<m>.<Ts>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let idxdsize : integer{} = 64 << UInt(H);
    var index : integer;
    var Rmhi : bit;
    case size of
        when ‘01’ => index = UInt(H::L::M); Rmhi = ‘0’;
        when ‘10’ => index = UInt(H::L); Rmhi = M;
        otherwise => EndOfDecode(Decode_UNDEF);
    end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rmhi::Rm);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64;
    let elements : integer{} = datasize DIV esize;
    let part : integer = UInt(Q);

</div>

###### Assembler Symbols

\<Va\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_va_option__2">​</a>

Is the destination width specifier, encoded in “size”:

| **size** | **\<Va\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `S`        |
| `10`     | `D`        |
| `11`     | `RESERVED` |

<!-- -->

\<d\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vb\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_vb_option__2">​</a>

Is the source width specifier, encoded in “size”:

| **size** | **\<Vb\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

<!-- -->

\<n\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_n__2">​</a>

Is the number of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<m\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_vm__5">​</a>

Is the number of the second SIMD&FP source register, encoded in “size:M:Rm”:

| **size** | **\<m\>**      |
|----------|----------------|
| `00`     | `RESERVED`     |
| `01`     | `UInt('0':Rm)` |
| `10`     | `UInt(M:Rm)`   |
| `11`     | `RESERVED`     |

Restricted to 0-15 when element size \<Ts\> is H.

<!-- -->

\<Ts\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_ts_option__5">​</a>

Is an element size specifier, encoded in “size”:

| **size** | **\<Ts\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

<!-- -->

\<index\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_index_option">​</a>

Is the element index, encoded in “size:H:L:M”:

| **size** | **\<index\>** |
|----------|---------------|
| `00`     | `RESERVED`    |
| `01`     | `UInt(H:L:M)` |
| `10`     | `UInt(H:L)`   |
| `11`     | `RESERVED`    |

<!-- -->

2  
<a href="" id="isa_sqdmlsl_advsimd_elt_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_ta_option__4">​</a>

Is an arrangement specifier, encoded in “size”:

| **size** | **\<Ta\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `4S`       |
| `10`     | `2D`       |
| `11`     | `RESERVED` |

<!-- -->

\<Vn\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_sqdmlsl_advsimd_elt_tb_option__4">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<Tb\>** |
|----------|-------|------------|
| `00`     | `x`   | `RESERVED` |
| `01`     | `0`   | `4H`       |
| `01`     | `1`   | `8H`       |
| `10`     | `0`   | `2S`       |
| `10`     | `1`   | `4S`       |
| `11`     | `x`   | `RESERVED` |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = Vpart{datasize}(n, part);
    let operand2 : bits(idxdsize) = V{idxdsize}(m);
    let operand3 : bits(2*datasize) = V{2*datasize}(d);
    var result : bits(2*datasize);
    var element1 : bits(esize);
    let element2 : bits(esize) = GetElem{esize, idxdsize}(operand2, index);
    var product : bits(2*esize);
    var accum : integer;
    var sat1 : boolean;
    var sat2 : boolean;
    for e = 0 to elements-1 do
        element1 = GetElem{esize, datasize}(operand1, e);
        (product, sat1) = SignedSatQ{2*esize}(2 * SInt(element1) * SInt(element2));
        let element3 : bits(2*esize) = GetElem{2*esize, 2*datasize}(operand3, e);
        accum = SInt(element3) - SInt(product);
        var res : bits(2*esize);
        (res, sat2) = SignedSatQ{2*esize}(accum);
        result = SetElem{2*datasize, 2*esize}(result, e, res);
        if sat1 || sat2 then FPSR().QC = ‘1’; end;
    end;
    V{2*datasize}(d) = result;

</div>
