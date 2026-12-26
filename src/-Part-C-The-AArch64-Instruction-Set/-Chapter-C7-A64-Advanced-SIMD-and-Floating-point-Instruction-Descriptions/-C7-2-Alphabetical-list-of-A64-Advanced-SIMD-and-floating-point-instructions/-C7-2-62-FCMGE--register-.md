##### ​C7.2.62
FCMGE (register)

##### C7.2.62 FCMGE (register)

Floating-point compare greater than or equal (vector)

This instruction reads each floating-point value in the first source SIMD&FP register and if the value is greater than or equal to the corresponding floating-point value in the second source SIMD&FP register sets every bit of the corresponding vector element in the destination SIMD&FP register to one, otherwise sets every bit of the corresponding vector element in the destination SIMD&FP register to zero.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-62-FCMGE--register-?lang=en#isa_fcmge_advsimd_reg_iclass_scalar_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-62-FCMGE--register-?lang=en#isa_fcmge_advsimd_reg_iclass_scalar_half_precision">Scalar half-precision</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-62-FCMGE--register-?lang=en#isa_fcmge_advsimd_reg_iclass_scalar_single_precision_and_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-62-FCMGE--register-?lang=en#isa_fcmge_advsimd_reg_iclass_scalar_single_precision_and_double_precision">Scalar single-precision and double-precision</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-62-FCMGE--register-?lang=en#isa_fcmge_advsimd_reg_iclass_vector_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-62-FCMGE--register-?lang=en#isa_fcmge_advsimd_reg_iclass_vector_half_precision">Vector half-precision</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-62-FCMGE--register-?lang=en#isa_fcmge_advsimd_reg_iclass_vector_single_precision_and_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-62-FCMGE--register-?lang=en#isa_fcmge_advsimd_reg_iclass_vector_single_precision_and_double_precision">Vector single-precision and double-precision</a>

###### Scalar half-precision

###### (FEAT_AdvSIMD && FEAT_FP16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad28?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad28" />

</div>

###### Encoding

<div>

    FCMGE  <Hd>, <Hn>, <Hm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FP16) then
        EndOfDecode(Decode_UNDEF);
    end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 16;
    let datasize : integer{} = esize;
    let elements : integer = 1;

</div>

###### Scalar single-precision and double-precision

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cf7?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cf7" />

</div>

###### Encoding

<div>

    FCMGE  <V><d>, <V><n>, <V><m>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 32 << UInt(sz);
    let datasize : integer{} = esize;
    let elements : integer = 1;

</div>

###### Vector half-precision

###### (FEAT_AdvSIMD && FEAT_FP16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7b7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7b7" />

</div>

###### Encoding

<div>

    FCMGE  <Vd>.<T>, <Vn>.<T>, <Vm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) || !IsFeatureImplemented(FEAT_FP16) then
        EndOfDecode(Decode_UNDEF);
    end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 16;
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer = datasize DIV esize;

</div>

###### Vector single-precision and double-precision

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0ed?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0ed" />

</div>

###### Encoding

<div>

    FCMGE  <Vd>.<T>, <Vn>.<T>, <Vm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if sz::Q == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 32 << UInt(sz);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer = datasize DIV esize;

</div>

###### Assembler Symbols

\<Hd\>  
<a href="" id="isa_fcmge_advsimd_reg_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Hn\>  
<a href="" id="isa_fcmge_advsimd_reg_hn">​</a>

Is the 16-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Hm\>  
<a href="" id="isa_fcmge_advsimd_reg_hm">​</a>

Is the 16-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<V\>  
<a href="" id="isa_fcmge_advsimd_reg_v_option__9">​</a>

Is a width specifier, encoded in “sz”:

| **sz** | **\<V\>** |
|--------|-----------|
| `0`    | `S`       |
| `1`    | `D`       |

<!-- -->

\<d\>  
<a href="" id="isa_fcmge_advsimd_reg_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<n\>  
<a href="" id="isa_fcmge_advsimd_reg_n__2">​</a>

Is the number of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<m\>  
<a href="" id="isa_fcmge_advsimd_reg_m__2">​</a>

Is the number of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<Vd\>  
<a href="" id="isa_fcmge_advsimd_reg_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fcmge_advsimd_reg_t_option__4">​</a>

For the “Vector half-precision” variant: is an arrangement specifier, encoded in “Q”:

| **Q** | **\<T\>** |
|-------|-----------|
| `0`   | `4H`      |
| `1`   | `8H`      |

<a href="" id="isa_fcmge_advsimd_reg_t_option__19">​</a>

For the “Vector single-precision and double-precision” variant: is an arrangement specifier, encoded in “sz:Q”:

| **sz** | **Q** | **\<T\>**  |
|--------|-------|------------|
| `0`    | `0`   | `2S`       |
| `0`    | `1`   | `4S`       |
| `1`    | `0`   | `RESERVED` |
| `1`    | `1`   | `2D`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_fcmge_advsimd_reg_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fcmge_advsimd_reg_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(datasize) = V{datasize}(m);
    var element1 : bits(esize);
    var element2 : bits(esize);
    var test_passed : boolean;
    let merge : boolean = elements == 1 && IsMerging(FPCR());
    var result : bits(128) = if merge then V{128}(m) else Zeros{128};
    for e = 0 to elements-1 do
        element1 = GetElem{esize, datasize}(operand1, e);
        element2 = GetElem{esize, datasize}(operand2, e);
        test_passed = FPCompareGE{esize}(element1, element2, FPCR());
        let mask : bits(esize) = if test_passed then Ones{esize} else Zeros{esize};
        result = SetElem{128, esize}(result, e, mask);
    end;
    V{128}(d) = result;

</div>
