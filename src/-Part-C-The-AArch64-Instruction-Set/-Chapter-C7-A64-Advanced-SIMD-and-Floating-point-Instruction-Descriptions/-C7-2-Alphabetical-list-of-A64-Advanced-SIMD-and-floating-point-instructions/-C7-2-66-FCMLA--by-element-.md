##### ​C7.2.66
FCMLA (by element)

##### C7.2.66 FCMLA (by element)

Floating-point complex multiply accumulate (by element)

This instruction operates on complex numbers that are represented in SIMD&FP registers as pairs of elements, with the more significant element holding the imaginary part of the number and the less significant element holding the real part of the number. Each element holds a floating-point value. It performs the following calculation on complex numbers from the first source register and the destination register with the specified complex number from the second source register:

- Considering the complex number from the second source register on an Argand diagram, the number is rotated counterclockwise by 0, 90, 180, or 270 degrees.
- The two elements of the transformed complex number are multiplied by:
  - The real element of the complex number from the first source register, if the transformation was a rotation by 0 or 180 degrees.
  - The imaginary element of the complex number from the first source register, if the transformation was a rotation by 90 or 270 degrees.
- The complex number resulting from that multiplication is added to the complex number from the destination register.

The multiplication and addition operations are performed as a fused multiply-add, without any intermediate rounding.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Vector

###### (FEAT_FCMA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b163?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b163" />

</div>

###### Encoding

<div>

    FCMLA  <Vd>.<T>, <Vn>.<T>, <Vm>.<Ts>[<index>], #<rotate>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FCMA) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘00’ || size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    if !IsFeatureImplemented(FEAT_FP16) && size == ‘01’ then EndOfDecode(Decode_UNDEF); end;
    if size == ‘10’ && (L == ‘1’ || Q == ‘0’) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘01’ && H == ‘1’ && Q == ‘0’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(M::Rm);
    var index : integer;
    if size == ‘01’ then index = UInt(H::L); end;
    if size == ‘10’ then index = UInt(H); end;
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fcmla_advsimd_elt_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fcmla_advsimd_elt_t_option__27">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `00`     | `x`   | `RESERVED` |
| `01`     | `0`   | `4H`       |
| `01`     | `1`   | `8H`       |
| `10`     | `0`   | `RESERVED` |
| `10`     | `1`   | `4S`       |
| `11`     | `x`   | `RESERVED` |

<!-- -->

\<Vn\>  
<a href="" id="isa_fcmla_advsimd_elt_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_fcmla_advsimd_elt_m_rm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “M:Rm” fields.

<!-- -->

\<Ts\>  
<a href="" id="isa_fcmla_advsimd_elt_ts_option__5">​</a>

Is an element size specifier, encoded in “size”:

| **size** | **\<Ts\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

<!-- -->

\<index\>  
<a href="" id="isa_fcmla_advsimd_elt_index_option__3">​</a>

Is the element index, encoded in “size:H:L”:

| **size** | **\<index\>** |
|----------|---------------|
| `00`     | `RESERVED`    |
| `01`     | `UInt(H:L)`   |
| `10`     | `UInt(H)`     |
| `11`     | `RESERVED`    |

<!-- -->

\<rotate\>  
<a href="" id="isa_fcmla_advsimd_elt_rotate_option">​</a>

Is the rotation, encoded in “rot”:

| **rot** | **\<rotate\>** |
|---------|----------------|
| `00`    | `0`            |
| `01`    | `90`           |
| `10`    | `180`          |
| `11`    | `270`          |

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(datasize) = V{datasize}(m);
    let operand3 : bits(datasize) = V{datasize}(d);
    var result : bits(datasize);
    for e = 0 to elements DIV 2-1 do
        var element1 : bits(esize);
        var element2 : bits(esize);
        var element3 : bits(esize);
        var element4 : bits(esize);
        case rot of
            when ‘00’ =>
                element1 = GetElem{esize, datasize}(operand2, index*2);
                element2 = GetElem{esize, datasize}(operand1, e*2);
                element3 = GetElem{esize, datasize}(operand2, index*2+1);
                element4 = GetElem{esize, datasize}(operand1, e*2);
            when ‘01’ =>
                element1 = FPNeg{esize}(GetElem{esize, datasize}(operand2, index*2+1), FPCR());
                element2 = GetElem{esize, datasize}(operand1, e*2+1);
                element3 = GetElem{esize, datasize}(operand2, index*2);
                element4 = GetElem{esize, datasize}(operand1, e*2+1);
            when ‘10’ =>
                element1 = FPNeg{esize}(GetElem{esize, datasize}(operand2, index*2), FPCR());
                element2 = GetElem{esize, datasize}(operand1, e*2);
                element3 = FPNeg{esize}(GetElem{esize, datasize}(operand2, index*2+1), FPCR());
                element4 = GetElem{esize, datasize}(operand1, e*2);
            when ‘11’ =>
                element1 = GetElem{esize, datasize}(operand2, index*2+1);
                element2 = GetElem{esize, datasize}(operand1, e*2+1);
                element3 = FPNeg{esize}(GetElem{esize, datasize}(operand2, index*2), FPCR());
                element4 = GetElem{esize, datasize}(operand1, e*2+1);
        end;
        let op3elt : bits(esize)   = GetElem{esize, datasize}(operand3, e*2);
        let op3elt2 : bits(esize)  = GetElem{esize, datasize}(operand3, e*2+1);
        let real_sum : bits(esize) = FPMulAdd{esize}(op3elt, element2, element1, FPCR());
        let imag_sum : bits(esize) = FPMulAdd{esize}(op3elt2, element4, element3, FPCR());
        result                     = SetElem{datasize, esize}(result, e*2, real_sum);
        result                     = SetElem{datasize, esize}(result, e*2+1, imag_sum);
    end;
    V{datasize}(d) = result;

</div>
