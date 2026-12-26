##### ​C7.2.48 FABS
(scalar)

##### C7.2.48 FABS (scalar)

Floating-point absolute value (scalar)

This instruction calculates the absolute value in the SIMD&FP source register and writes the result to the SIMD&FP destination register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad02?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad02" />

</div>

###### Encoding for the Half-precision variant

(FEAT_FP16) Applies when `(ftype == '11')`

<div>

    FABS  <Hd>, <Hn>

</div>

###### Encoding for the Single-precision variant

(FEAT_FP) Applies when `(ftype == '00')`

<div>

    FABS  <Sd>, <Sn>

</div>

###### Encoding for the Double-precision variant

(FEAT_FP) Applies when `(ftype == '01')`

<div>

    FABS  <Dd>, <Dn>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘11’ && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let esize : integer{} = 8 << UInt(ftype XOR ‘10’);

</div>

###### Assembler Symbols

\<Hd\>  
<a href="" id="isa_fabs_float_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Hn\>  
<a href="" id="isa_fabs_float_hn__2">​</a>

Is the 16-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Sd\>  
<a href="" id="isa_fabs_float_sd">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_fabs_float_sn">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_fabs_float_dd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_fabs_float_dn">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let operand : bits(esize) = V{esize}(n);
    var result : bits(128) = if IsMerging(FPCR()) then V{128}(d) else Zeros{128};
    result[0+:esize] = FPAbs{esize}(operand, FPCR());
    V{128}(d) = result;

</div>
