##### ​C7.2.57
FCADD

##### C7.2.57 FCADD

Floating-point complex add

This instruction operates on complex numbers that are represented in SIMD&FP registers as pairs of elements, with the more significant element holding the imaginary part of the number and the less significant element holding the real part of the number. Each element holds a floating-point value. It performs the following calculation on the corresponding complex number element pairs from the two source registers:

- Considering the complex number from the second source register on an Argand diagram, the number is rotated counterclockwise by 90 or 270 degrees.
- The rotated complex number is added to the complex number from the first source register.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Vector

###### (FEAT_FCMA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b25c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b25c" />

</div>

###### Encoding

<div>

    FCADD  <Vd>.<T>, <Vn>.<T>, <Vm>.<T>, #<rotate>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FCMA) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    if size == ‘01’ && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
    if Q == ‘0’ && size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer = datasize DIV esize;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fcadd_advsimd_vec_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fcadd_advsimd_vec_t_option__22">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `00`     | `x`   | `RESERVED` |
| `01`     | `0`   | `4H`       |
| `01`     | `1`   | `8H`       |
| `10`     | `0`   | `2S`       |
| `10`     | `1`   | `4S`       |
| `11`     | `0`   | `RESERVED` |
| `11`     | `1`   | `2D`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_fcadd_advsimd_vec_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fcadd_advsimd_vec_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<rotate\>  
<a href="" id="isa_fcadd_advsimd_vec_rotate_option__2">​</a>

Is the rotation, encoded in “rot”:

| **rot** | **\<rotate\>** |
|---------|----------------|
| `0`     | `90`           |
| `1`     | `270`          |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(datasize) = V{datasize}(m);
    var result : bits(datasize);
    var element1 : bits(esize);
    var element3 : bits(esize);
    for e = 0 to elements DIV 2-1 do
        case rot of
            when ‘0’ =>
                element1 = FPNeg{esize}(GetElem{esize, datasize}(operand2, e*2+1), FPCR());
                element3 = GetElem{esize, datasize}(operand2, e*2);
            when ‘1’ =>
                element1 = GetElem{esize, datasize}(operand2, e*2+1);
                element3 = FPNeg{esize}(GetElem{esize, datasize}(operand2, e*2), FPCR());
        end;
        let op1elt : bits(esize) = GetElem{esize, datasize}(operand1, e*2);
        let op1elt2 : bits(esize) = GetElem{esize, datasize}(operand1, e*2+1);
        let real_sum : bits(esize) = FPAdd{esize}(op1elt, element1, FPCR());
        let imag_sum : bits(esize) = FPAdd{esize}(op1elt2, element3, FPCR());
        result = SetElem{datasize, esize}(result, e*2, real_sum);
        result = SetElem{datasize, esize}(result, e*2+1, imag_sum);
    end;
    V{datasize}(d) = result;

</div>
