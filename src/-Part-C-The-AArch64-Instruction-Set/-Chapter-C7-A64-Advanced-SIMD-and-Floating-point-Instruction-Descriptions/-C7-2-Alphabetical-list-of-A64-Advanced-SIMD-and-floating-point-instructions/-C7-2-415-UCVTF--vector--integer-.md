##### ​C7.2.415
UCVTF (vector, integer)

##### C7.2.415 UCVTF (vector, integer)

Unsigned integer convert to floating-point (vector)

This instruction converts each element in a vector from an unsigned integer value to a floating-point value using the rounding mode that is specified by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, and writes the result to the SIMD&FP destination register.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

The scalar variants are legal in Streaming SVE mode if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_fprcvt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_fprcvt">FEAT_FPRCVT</a> is implemented.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-415-UCVTF--vector--integer-?lang=en#isa_ucvtf_advsimd_int_iclass_scalar_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-415-UCVTF--vector--integer-?lang=en#isa_ucvtf_advsimd_int_iclass_scalar_half_precision">Scalar half-precision</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-415-UCVTF--vector--integer-?lang=en#isa_ucvtf_advsimd_int_iclass_scalar_single_precision_and_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-415-UCVTF--vector--integer-?lang=en#isa_ucvtf_advsimd_int_iclass_scalar_single_precision_and_double_precision">Scalar single-precision and double-precision</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-415-UCVTF--vector--integer-?lang=en#isa_ucvtf_advsimd_int_iclass_vector_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-415-UCVTF--vector--integer-?lang=en#isa_ucvtf_advsimd_int_iclass_vector_half_precision">Vector half-precision</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-415-UCVTF--vector--integer-?lang=en#isa_ucvtf_advsimd_int_iclass_vector_single_precision_and_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-415-UCVTF--vector--integer-?lang=en#isa_ucvtf_advsimd_int_iclass_vector_single_precision_and_double_precision">Vector single-precision and double-precision</a>

###### Scalar half-precision

###### (FEAT_AdvSIMD && FEAT_FP16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9a5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9a5" />

</div>

###### Encoding

<div>

    UCVTF  <Hd>, <Hn>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FP16) then
        EndOfDecode(Decode_UNDEF);
    end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let esize : integer{} = 16;
    let datasize : integer{} = esize;
    let elements : integer{} = 1;
    let unsigned : boolean = TRUE;

</div>

###### Scalar single-precision and double-precision

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a11d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a11d" />

</div>

###### Encoding

<div>

    UCVTF  <V><d>, <V><n>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let esize : integer{} = 32 << UInt(sz);
    let datasize : integer{} = esize;
    let elements : integer{} = 1;
    let unsigned : boolean = TRUE;

</div>

###### Vector half-precision

###### (FEAT_AdvSIMD && FEAT_FP16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b08b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b08b" />

</div>

###### Encoding

<div>

    UCVTF  <Vd>.<T>, <Vn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FP16) then
        EndOfDecode(Decode_UNDEF);
    end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let esize : integer{} = 16;
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let unsigned : boolean = TRUE;

</div>

###### Vector single-precision and double-precision

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afac?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afac" />

</div>

###### Encoding

<div>

    UCVTF  <Vd>.<T>, <Vn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if sz::Q == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let esize : integer{} = 32 << UInt(sz);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let unsigned : boolean = TRUE;

</div>

###### Assembler Symbols

\<Hd\>  
<a href="" id="isa_ucvtf_advsimd_int_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Hn\>  
<a href="" id="isa_ucvtf_advsimd_int_hn__2">​</a>

Is the 16-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<V\>  
<a href="" id="isa_ucvtf_advsimd_int_v_option__9">​</a>

Is a width specifier, encoded in “sz”:

| **sz** | **\<V\>** |
|--------|-----------|
| `0`    | `S`       |
| `1`    | `D`       |

<!-- -->

\<d\>  
<a href="" id="isa_ucvtf_advsimd_int_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<n\>  
<a href="" id="isa_ucvtf_advsimd_int_n__3">​</a>

Is the number of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vd\>  
<a href="" id="isa_ucvtf_advsimd_int_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_ucvtf_advsimd_int_t_option__4">​</a>

For the “Vector half-precision” variant: is an arrangement specifier, encoded in “Q”:

| **Q** | **\<T\>** |
|-------|-----------|
| `0`   | `4H`      |
| `1`   | `8H`      |

<a href="" id="isa_ucvtf_advsimd_int_t_option__19">​</a>

For the “Vector single-precision and double-precision” variant: is an arrangement specifier, encoded in “sz:Q”:

| **sz** | **Q** | **\<T\>**  |
|--------|-------|------------|
| `0`    | `0`   | `2S`       |
| `0`    | `1`   | `4S`       |
| `1`    | `0`   | `RESERVED` |
| `1`    | `1`   | `2D`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_ucvtf_advsimd_int_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    if elements == 1 && IsFeatureImplemented(FEAT_FPRCVT) then
        AArch64_CheckFPEnabled();
    else
        AArch64_CheckFPAdvSIMDEnabled();
    end;
    let operand : bits(datasize) = V{datasize}(n);
    let merge : boolean = elements == 1 && IsMerging(FPCR());
    var result : bits(128) = if merge then V{128}(d) else Zeros{128};
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let fracbits : integer = 0;
    var element : bits(esize);
    for e = 0 to elements-1 do
        element = GetElem{esize, datasize}(operand, e);
        let converted : bits(esize) = FixedToFP{esize, esize}(element, fracbits, unsigned, FPCR(),
                                                              rounding);
        result = SetElem{128, esize}(result, e, converted);
    end;
    V{128}(d) = result;

</div>
