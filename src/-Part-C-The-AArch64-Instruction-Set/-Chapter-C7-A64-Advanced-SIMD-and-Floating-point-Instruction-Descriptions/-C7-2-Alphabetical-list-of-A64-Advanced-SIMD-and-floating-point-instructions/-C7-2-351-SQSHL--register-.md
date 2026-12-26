##### ​C7.2.351
SQSHL (register)

##### C7.2.351 SQSHL (register)

Signed saturating shift left (register)

This instruction takes each element in the vector of the first source SIMD&FP register, shifts each element by a value from the least significant byte of the corresponding element of the second source SIMD&FP register, places the results in a vector, and writes the vector to the destination SIMD&FP register.

If the shift value is positive, the operation is a left shift. Otherwise, it is a right shift. The results are truncated. For rounded results, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-347-SQRSHL?lang=en#isa_sqrshl_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-347-SQRSHL?lang=en#isa_sqrshl_advsimd">SQRSHL</a>.

If overflow occurs with any of the results, those results are saturated. If saturation occurs, the cumulative saturation bit <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a>.QC is set.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-351-SQSHL--register-?lang=en#isa_sqshl_advsimd_reg_iclass_scalar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-351-SQSHL--register-?lang=en#isa_sqshl_advsimd_reg_iclass_scalar">Scalar</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-351-SQSHL--register-?lang=en#isa_sqshl_advsimd_reg_iclass_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-351-SQSHL--register-?lang=en#isa_sqshl_advsimd_reg_iclass_vector">Vector</a>

###### Scalar

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af8e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af8e" />

</div>

###### Encoding

<div>

    SQSHL  <V><d>, <V><n>, <V><m>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if S == ‘0’ && size != ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let unsigned : boolean = FALSE;
    let rounding : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = esize;
    let elements : integer = 1;

</div>

###### Vector

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fb9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fb9" />

</div>

###### Encoding

<div>

    SQSHL  <Vd>.<T>, <Vn>.<T>, <Vm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if size::Q == ‘110’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let unsigned : boolean = FALSE;
    let rounding : boolean = FALSE;
    let esize : integer{} = 8 << UInt(size);
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer = datasize DIV esize;

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_sqshl_advsimd_reg_v_option__7">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<d\>  
<a href="" id="isa_sqshl_advsimd_reg_d">​</a>

Is the number of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<n\>  
<a href="" id="isa_sqshl_advsimd_reg_n__2">​</a>

Is the number of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<m\>  
<a href="" id="isa_sqshl_advsimd_reg_m__2">​</a>

Is the number of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<Vd\>  
<a href="" id="isa_sqshl_advsimd_reg_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqshl_advsimd_reg_t_option">​</a>

Is an arrangement specifier, encoded in “size:Q”:

| **size** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `00`     | `0`   | `8B`       |
| `00`     | `1`   | `16B`      |
| `01`     | `0`   | `4H`       |
| `01`     | `1`   | `8H`       |
| `10`     | `0`   | `2S`       |
| `10`     | `1`   | `4S`       |
| `11`     | `0`   | `RESERVED` |
| `11`     | `1`   | `2D`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_sqshl_advsimd_reg_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_sqshl_advsimd_reg_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(datasize) = V{datasize}(m);
    var result : bits(datasize);
    var sat : boolean;
    for e = 0 to elements-1 do
        let op1elt : bits(esize) = GetElem{esize, datasize}(operand1, e);
        var element : integer = SInt(op1elt);
        let op2elt : bits(esize) = GetElem{esize, datasize}(operand2, e);
        var shift : integer = ShiftSat(SInt(op2elt[7:0]), esize);
        if shift >= 0 then // left shift
            element = element << shift;
        else               // right shift
            shift = -shift;
            element = RShr(element, shift, rounding);
        end;
        var res : bits(esize);
        (res, sat) = SatQ{esize}(element, unsigned);
        result = SetElem{datasize, esize}(result, e, res);
        if sat then FPSR().QC = ‘1’; end;
    end;
    V{datasize}(d) = result;

</div>
