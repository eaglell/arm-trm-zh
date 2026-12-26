##### ​C7.2.345
SQRDMULH (by element)

##### C7.2.345 SQRDMULH (by element)

Signed saturating rounding doubling multiply returning high half (by element)

This instruction multiplies each vector element in the first source SIMD&FP register by the specified vector element of the second source SIMD&FP register, doubles the results, places the most significant half of the final results into a vector, and writes the vector to the destination SIMD&FP register.

The results are rounded. For truncated results, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-336-SQDMULH--by-element-?lang=en#isa_sqdmulh_advsimd_elt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-336-SQDMULH--by-element-?lang=en#isa_sqdmulh_advsimd_elt">SQDMULH</a>.

If any of the results overflows, they are saturated. If saturation occurs, the cumulative saturation bit <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.QC is set.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-345-SQRDMULH--by-element-?lang=en#isa_sqrdmulh_advsimd_elt_iclass_scalar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-345-SQRDMULH--by-element-?lang=en#isa_sqrdmulh_advsimd_elt_iclass_scalar">Scalar</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-345-SQRDMULH--by-element-?lang=en#isa_sqrdmulh_advsimd_elt_iclass_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-345-SQRDMULH--by-element-?lang=en#isa_sqrdmulh_advsimd_elt_iclass_vector">Vector</a>

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b270?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b270" />

</div>

###### Encoding

<div>

    SQRDMULH  <V><d>, <V><n>, V<m>.<Ts>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let idxdsize : integer{} = 64 << UInt(H);
    var index : integer;
    var Rmhi : bit;
    case size of
        when ‘01’ => index = UInt(H::L::M); Rmhi = ‘0’;
        when ‘10’ => index = UInt(H::L);   Rmhi = M;
        otherwise => EndOfDecode(Decode_UNDEF);
    end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rmhi::Rm);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = esize;
    let elements : integer{} = 1;
    let round : boolean = TRUE;

</div>

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cf9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cf9" />

</div>

###### Encoding

<div>

    SQRDMULH  <Vd>.<T>, <Vn>.<T>, V<m>.<Ts>[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let idxdsize : integer{} = 64 << UInt(H);
    var index : integer;
    var Rmhi : bit;
    case size of
        when ‘01’ => index = UInt(H::L::M); Rmhi = ‘0’;
        when ‘10’ => index = UInt(H::L);   Rmhi = M;
        otherwise => EndOfDecode(Decode_UNDEF);
    end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rmhi::Rm);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let round : boolean = TRUE;

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_sqrdmulh_advsimd_elt_v_option__8">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

<!-- -->

\<d\>  
<a href="" id="isa_sqrdmulh_advsimd_elt_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<n\>  
<a href="" id="isa_sqrdmulh_advsimd_elt_n__2">​</a>

Is the number of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<m\>  
<a href="" id="isa_sqrdmulh_advsimd_elt_vm__5">​</a>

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
<a href="" id="isa_sqrdmulh_advsimd_elt_ts_option__5">​</a>

Is an element size specifier, encoded in “size”:

| **size** | **\<Ts\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

<!-- -->

\<index\>  
<a href="" id="isa_sqrdmulh_advsimd_elt_index_option">​</a>

Is the element index, encoded in “size:H:L:M”:

| **size** | **\<index\>** |
|----------|---------------|
| `00`     | `RESERVED`    |
| `01`     | `UInt(H:L:M)` |
| `10`     | `UInt(H:L)`   |
| `11`     | `RESERVED`    |

<!-- -->

\<Vd\>  
<a href="" id="isa_sqrdmulh_advsimd_elt_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqrdmulh_advsimd_elt_t_option__18">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `00`     | `x`   | `RESERVED` |
| `01`     | `0`   | `4H`       |
| `01`     | `1`   | `8H`       |
| `10`     | `0`   | `2S`       |
| `10`     | `1`   | `4S`       |
| `11`     | `x`   | `RESERVED` |

<!-- -->

\<Vn\>  
<a href="" id="isa_sqrdmulh_advsimd_elt_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(idxdsize) = V{idxdsize}(m);
    var result : bits(datasize);
    var element1 : bits(esize);
    let element2 : bits(esize) = GetElem{esize, idxdsize}(operand2, index);
    var product : integer;
    var sat : boolean;
    for e = 0 to elements-1 do
        element1 = GetElem{esize, datasize}(operand1, e);
        product = 2 * SInt(element1) * SInt(element2);
        product = RShr(product, esize, round);
        // The following only saturates if both signed elements equal -(2^(esize-1))
        var res : bits(esize);
        (res, sat) = SignedSatQ{esize}(product);
        result = SetElem{datasize, esize}(result, e, res);
        if sat then FPSR().QC = ‘1’; end;
    end;
    V{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
