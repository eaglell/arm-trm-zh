##### ​C7.2.171
FNMADD

##### C7.2.171 FNMADD

Floating-point negated fused multiply-add (scalar)

This instruction multiplies the values of the first two SIMD&FP source registers, negates the product, subtracts the value of the third SIMD&FP source register, and writes the result to the destination SIMD&FP register.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f40?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f40" />

</div>

###### Encoding for the Half-precision variant

(FEAT_FP16) Applies when `(ftype == '11')`

<div>

    FNMADD  <Hd>, <Hn>, <Hm>, <Ha>

</div>

###### Encoding for the Single-precision variant

(FEAT_FP) Applies when `(ftype == '00')`

<div>

    FNMADD  <Sd>, <Sn>, <Sm>, <Sa>

</div>

###### Encoding for the Double-precision variant

(FEAT_FP) Applies when `(ftype == '01')`

<div>

    FNMADD  <Dd>, <Dn>, <Dm>, <Da>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘11’ && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let a : integer{} = UInt(Ra);
    let esize : integer{} = 8 << UInt(ftype XOR ‘10’);

</div>

###### Assembler Symbols

\<Hd\>  
<a href="" id="isa_fnmadd_float_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Hn\>  
<a href="" id="isa_fnmadd_float_hn__5">​</a>

Is the 16-bit name of the first SIMD&FP source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Hm\>  
<a href="" id="isa_fnmadd_float_hm__2">​</a>

Is the 16-bit name of the second SIMD&FP source register holding the multiplier, encoded in the “Rm” field.

<!-- -->

\<Ha\>  
<a href="" id="isa_fnmadd_float_ha">​</a>

Is the 16-bit name of the third SIMD&FP source register holding the addend, encoded in the “Ra” field.

<!-- -->

\<Sd\>  
<a href="" id="isa_fnmadd_float_sd">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_fnmadd_float_sn__6">​</a>

Is the 32-bit name of the first SIMD&FP source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_fnmadd_float_sm__2">​</a>

Is the 32-bit name of the second SIMD&FP source register holding the multiplier, encoded in the “Rm” field.

<!-- -->

\<Sa\>  
<a href="" id="isa_fnmadd_float_sa">​</a>

Is the 32-bit name of the third SIMD&FP source register holding the addend, encoded in the “Ra” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_fnmadd_float_dd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_fnmadd_float_dn__5">​</a>

Is the 64-bit name of the first SIMD&FP source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_fnmadd_float_dm__2">​</a>

Is the 64-bit name of the second SIMD&FP source register holding the multiplier, encoded in the “Rm” field.

<!-- -->

\<Da\>  
<a href="" id="isa_fnmadd_float_da">​</a>

Is the 64-bit name of the third SIMD&FP source register holding the addend, encoded in the “Ra” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let addend : bits(esize)   = FPNeg{esize}(V{esize}(a), FPCR());
    let operand1 : bits(esize) = FPNeg{esize}(V{esize}(n), FPCR());
    let operand2 : bits(esize) = V{esize}(m);
    var result : bits(128) = if IsMerging(FPCR()) then V{128}(a) else Zeros{128};
    result[0+:esize] = FPMulAdd{esize}(addend, operand1, operand2, FPCR());
    V{128}(d) = result;

</div>
