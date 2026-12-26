##### ​C7.2.73
FCVT

##### C7.2.73 FCVT

Floating-point convert precision (scalar)

This instruction converts the floating-point value in the SIMD&FP source register to the precision for the destination register data type using the rounding mode that is determined by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a> and writes the result to the SIMD&FP destination register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

###### Floating-point

###### (FEAT_FP)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89962?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89962" />

</div>

###### Encoding for the Half-precision to single-precision variant

Applies when `(ftype == '11' && opc == '00')`

<div>

    FCVT  <Sd>, <Hn>

</div>

###### Encoding for the Half-precision to double-precision variant

Applies when `(ftype == '11' && opc == '01')`

<div>

    FCVT  <Dd>, <Hn>

</div>

###### Encoding for the Single-precision to half-precision variant

Applies when `(ftype == '00' && opc == '11')`

<div>

    FCVT  <Hd>, <Sn>

</div>

###### Encoding for the Single-precision to double-precision variant

Applies when `(ftype == '00' && opc == '01')`

<div>

    FCVT  <Dd>, <Sn>

</div>

###### Encoding for the Double-precision to half-precision variant

Applies when `(ftype == '01' && opc == '11')`

<div>

    FCVT  <Hd>, <Dn>

</div>

###### Encoding for the Double-precision to single-precision variant

Applies when `(ftype == '01' && opc == '00')`

<div>

    FCVT  <Sd>, <Dn>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if ftype == opc || ftype == ‘10’ || opc == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let srcsize : integer{} = 8 << UInt(ftype XOR ‘10’);
    let dstsize : integer{} = 8 << UInt(opc XOR ‘10’);

</div>

###### Assembler Symbols

\<Sd\>  
<a href="" id="isa_fcvt_float_sd">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Hn\>  
<a href="" id="isa_fcvt_float_hn__2">​</a>

Is the 16-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_fcvt_float_dd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Hd\>  
<a href="" id="isa_fcvt_float_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_fcvt_float_sn">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_fcvt_float_dn">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let operand : bits(srcsize) = V{srcsize}(n);
    var result : bits(128) = if IsMerging(FPCR()) then V{128}(d) else Zeros{128};
    result[0+:dstsize] = FPConvert{dstsize, srcsize}(operand, FPCR());
    V{128}(d) = result;

</div>
