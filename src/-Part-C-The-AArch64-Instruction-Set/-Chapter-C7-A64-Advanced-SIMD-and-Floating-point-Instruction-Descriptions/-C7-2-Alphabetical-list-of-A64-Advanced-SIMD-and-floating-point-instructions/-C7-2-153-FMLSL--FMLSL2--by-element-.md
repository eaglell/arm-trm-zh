##### ​C7.2.153
FMLSL, FMLSL2 (by element)

##### C7.2.153 FMLSL, FMLSL2 (by element)

Floating-point fused multiply-subtract long from accumulator (by element)

This instruction multiplies the half-precision elements of the first source SIMD&FP register by the indexed half-precision element of the second source SIMD&FP register. The products are subtracted without intermediate rounding from the corresponding single-precision elements of the destination SIMD&FP register.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

In Armv8.2 and Armv8.3, this is an <span class="small">OPTIONAL</span> instruction. From Armv8.4, it is mandatory for all implementations to support it.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-153-FMLSL--FMLSL2--by-element-?lang=en#isa_fmlsl_advsimd_elt_iclass_fmlsl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-153-FMLSL--FMLSL2--by-element-?lang=en#isa_fmlsl_advsimd_elt_iclass_fmlsl">FMLSL</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-153-FMLSL--FMLSL2--by-element-?lang=en#isa_fmlsl_advsimd_elt_iclass_fmlsl2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-153-FMLSL--FMLSL2--by-element-?lang=en#isa_fmlsl_advsimd_elt_iclass_fmlsl2">FMLSL2</a>

###### FMLSL

###### (FEAT_FHM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f4d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f4d" />

</div>

###### Encoding

<div>

    FMLSL  <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FHM) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(‘0’::Rm);    // Vm can only be in bottom 16 registers.
    let index : integer{} = UInt(H::L::M);
    let esize : integer{} = 32;
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let part : integer = 0;

</div>

###### FMLSL2

###### (FEAT_FHM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a78c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a78c" />

</div>

###### Encoding

<div>

    FMLSL2  <Vd>.<Ta>, <Vn>.<Tb>, <Vm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FHM) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(‘0’::Rm);    // Vm can only be in bottom 16 registers.
    let index : integer{} = UInt(H::L::M);
    let esize : integer{} = 32;
    let datasize : integer{} = 64 << UInt(Q);
    let elements : integer{} = datasize DIV esize;
    let part : integer = 1;

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_fmlsl_advsimd_elt_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Ta\>  
<a href="" id="isa_fmlsl_advsimd_elt_ta_option__6">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Ta\>** |
|-------|------------|
| `0`   | `2S`       |
| `1`   | `4S`       |

<!-- -->

\<Vn\>  
<a href="" id="isa_fmlsl_advsimd_elt_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_fmlsl_advsimd_elt_tb_option__6">​</a>

Is an arrangement specifier, encoded in “Q”:

| **Q** | **\<Tb\>** |
|-------|------------|
| `0`   | `2H`       |
| `1`   | `4H`       |

<!-- -->

\<Vm\>  
<a href="" id="isa_fmlsl_advsimd_elt_vm">​</a>

Is the name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<index\>  
<a href="" id="isa_fmlsl_advsimd_elt_index__13">​</a>

Is the element index, encoded in the “H:L:M” fields.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand1 : bits(datasize DIV 2) = Vpart{datasize DIV 2}(n, part);
    let operand2 : bits(128) = V{128}(m);
    let operand3 : bits(datasize) = V{datasize}(d);
    var result : bits(datasize);
    var element1 : bits(esize DIV 2);
    let element2 : bits(esize DIV 2) = GetElem{esize DIV 2, 128}(operand2, index);
    for e = 0 to elements-1 do
        let op1elt : bits(esize DIV 2) = GetElem{esize DIV 2, datasize DIV 2}(operand1, e);
        element1 = FPNeg{esize DIV 2}(op1elt, FPCR());
        let element3 : bits(esize) = GetElem{esize, datasize}(operand3, e);
        let sum : bits(esize) = FPMulAddH(element3, element1, element2, FPCR());
        result = SetElem{datasize, esize}(result, e, sum);
    end;
    V{datasize}(d) = result;

</div>
