##### ​C7.2.87
FCVTN, FCVTN2 (double to single-precision, single to
half-precision)

##### C7.2.87 FCVTN, FCVTN2 (double to single-precision, single to half-precision)

Floating-point convert to lower precision narrow (vector)

This instruction reads each vector element in the SIMD&FP source register, converts each result to half the precision of the source element, writes the final result to a vector, and writes the vector to the lower or upper half of the destination SIMD&FP register. The destination vector elements are half as long as the source vector elements. The rounding mode is determined by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>.

`FCVTN` writes the vector to the lower half of the destination register and clears the upper half. `FCVTN2` writes the vector to the upper half of the destination register without affecting the other bits of the register.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Vector single-precision and double-precision

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b025?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b025" />

</div>

###### Encoding

<div>

    FCVTN{2}  <Vd>.<Tb>, <Vn>.<Ta>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let esize : integer{} = 16 << UInt(sz);
    let datasize : integer{} = 64;
    let part : integer = UInt(Q);
    let elements : integer{} = datasize DIV esize;

</div>

###### Assembler Symbols

2  
<a href="" id="isa_fcvtn_advsimd_s_2_option">​</a>

Is the second and upper half specifier. If present, it causes the operation to be performed on the upper 64 bits of the registers holding the narrower elements, and is encoded in “Q”:

| **Q** | **2**       |
|-------|-------------|
| `0`   | `[absent]`  |
| `1`   | `[present]` |

<!-- -->

\<Vd\>  
<a href="" id="isa_fcvtn_advsimd_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_fcvtn_advsimd_tb_option__9">​</a>

Is an arrangement specifier, encoded in “sz:Q”:

| **sz** | **Q** | **\<Tb\>** |
|--------|-------|------------|
| `0`    | `0`   | `4H`       |
| `0`    | `1`   | `8H`       |
| `1`    | `0`   | `2S`       |
| `1`    | `1`   | `4S`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_fcvtn_advsimd_vn">​</a>

Is the name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_fcvtn_advsimd_ta_option__9">​</a>

Is an arrangement specifier, encoded in “sz”:

| **sz** | **\<Ta\>** |
|--------|------------|
| `0`    | `4S`       |
| `1`    | `2D`       |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(2*datasize) = V{2*datasize}(n);
    var result : bits(datasize);
    for e = 0 to elements-1 do
        let opelt : bits(2*esize) = GetElem{2*esize, 2*datasize}(operand, e);
        let converted : bits(esize) = FPConvert{esize, 2*esize}(opelt, FPCR());
        result = SetElem{datasize, esize}(result, e, converted);
    end;
    Vpart{datasize}(d, part) = result;

</div>
