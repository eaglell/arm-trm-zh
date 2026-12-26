##### ​C7.2.280
SCVTF (vector, fixed-point)

##### C7.2.280 SCVTF (vector, fixed-point)

Signed fixed-point convert to floating-point (vector)

This instruction converts each element in a vector from fixed-point to floating-point using the rounding mode that is specified by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, and writes the result to the SIMD&FP destination register.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-280-SCVTF--vector--fixed-point-?lang=en#isa_scvtf_advsimd_fix_iclass_scalar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-280-SCVTF--vector--fixed-point-?lang=en#isa_scvtf_advsimd_fix_iclass_scalar">Scalar</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-280-SCVTF--vector--fixed-point-?lang=en#isa_scvtf_advsimd_fix_iclass_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-280-SCVTF--vector--fixed-point-?lang=en#isa_scvtf_advsimd_fix_iclass_vector">Vector</a>

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adf8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adf8" />

</div>

###### Encoding

<div>

    SCVTF  <V><d>, <V><n>, #<fbits>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if immh == ‘000x’ || (immh == ‘001x’ && !IsFeatureImplemented(FEAT_FP16)) then
        EndOfDecode(Decode_UNDEF);
    end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = if immh == ‘1xxx’ then 64 else if immh == ‘01xx’ then 32 else 16;
    let datasize : integer{} = esize;
    let elements : integer{} = 1;
    let fracbits : integer = esize * 2 - UInt(immh::immb);
    let unsigned : boolean = FALSE;

</div>

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a97?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a97" />

</div>

###### Encoding

<div>

    SCVTF  <Vd>.<T>, <Vn>.<T>, #<fbits>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if immh == ‘000x’ || (immh == ‘001x’ && !IsFeatureImplemented(FEAT_FP16)) then
        EndOfDecode(Decode_UNDEF);
    end;
    if immh[3]::Q == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = if immh == ‘1xxx’ then 64 else if immh == ‘01xx’ then 32 else 16;
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let fracbits : integer = esize * 2 - UInt(immh::immb);
    let unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_scvtf_advsimd_fix_v_option__6">​</a>

Is a width specifier, encoded in “immh”:

| **immh** | **\<V\>**  | **Architectural Feature** |
|----------|------------|---------------------------|
| `0001`   | `RESERVED` | `-`                       |
| `001x`   | `H`        | `FEAT_FP16`               |
| `01xx`   | `S`        | `-`                       |
| `1xxx`   | `D`        | `-`                       |

<!-- -->

\<d\>  
<a href="" id="isa_scvtf_advsimd_fix_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<n\>  
<a href="" id="isa_scvtf_advsimd_fix_n__3">​</a>

Is the number of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<fbits\>  
<a href="" id="isa_scvtf_advsimd_fix_immh_shift__3">​</a>

For the “Scalar” variant: is the number of fractional bits, in the range 1 to the operand width, encoded in “immh:immb”:

| **immh** | **\<fbits\>**           |
|----------|-------------------------|
| `0001`   | `RESERVED`              |
| `001x`   | `32 - UInt(immh:immb)`  |
| `01xx`   | `64 - UInt(immh:immb)`  |
| `1xxx`   | `128 - UInt(immh:immb)` |

<a href="" id="isa_scvtf_advsimd_fix_immh_shift__9">​</a>

For the “Vector” variant: is the number of fractional bits, in the range 1 to the element width, encoded in “immh:immb”:

| **immh** | **\<fbits\>**           |
|----------|-------------------------|
| `0001`   | `RESERVED`              |
| `001x`   | `32 - UInt(immh:immb)`  |
| `01xx`   | `64 - UInt(immh:immb)`  |
| `1xxx`   | `128 - UInt(immh:immb)` |

<!-- -->

\<Vd\>  
<a href="" id="isa_scvtf_advsimd_fix_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_scvtf_advsimd_fix_t_option__16">​</a>

Is an arrangement specifier, encoded in “immh:Q”:

| **immh** | **Q** | **\<T\>**  | **Architectural Feature** |
|----------|-------|------------|---------------------------|
| `0001`   | `x`   | `RESERVED` | `-`                       |
| `001x`   | `0`   | `4H`       | `FEAT_FP16`               |
| `001x`   | `1`   | `8H`       | `FEAT_FP16`               |
| `01xx`   | `0`   | `2S`       | `-`                       |
| `01xx`   | `1`   | `4S`       | `-`                       |
| `1xxx`   | `0`   | `RESERVED` | `-`                       |
| `1xxx`   | `1`   | `2D`       | `-`                       |

<!-- -->

\<Vn\>  
<a href="" id="isa_scvtf_advsimd_fix_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(datasize)  = V{datasize}(n);
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merge : boolean = elements == 1 && IsMerging(FPCR());
    var result : bits(128) = if merge then V{128}(d) else Zeros{128};
    var element : bits(esize);
    for e = 0 to elements-1 do
        element = GetElem{esize, datasize}(operand, e);
        let converted : bits(esize) = FixedToFP{esize, esize}(element, fracbits, unsigned, FPCR(),
                                                              rounding);
        result = SetElem{128, esize}(result, e, converted);
    end;
    V{128}(d) = result;

</div>
