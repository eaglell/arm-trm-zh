##### ​C7.2.416
UCVTF (scalar, fixed-point)

##### C7.2.416 UCVTF (scalar, fixed-point)

Unsigned fixed-point convert to floating-point (scalar)

This instruction converts the unsigned value in the 32-bit or 64-bit general-purpose source register to a floating-point value using the rounding mode that is specified by the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, and writes the result to the SIMD&FP destination register.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7c2?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7c2" />

</div>

###### Encoding for the 32-bit to half-precision variant

(FEAT_FP16) Applies when `(sf == '0' && ftype == '11')`

<div>

    UCVTF  <Hd>, <Wn>, #<fbits>

</div>

###### Encoding for the 64-bit to half-precision variant

(FEAT_FP16) Applies when `(sf == '1' && ftype == '11')`

<div>

    UCVTF  <Hd>, <Xn>, #<fbits>

</div>

###### Encoding for the 32-bit to single-precision variant

(FEAT_FP) Applies when `(sf == '0' && ftype == '00')`

<div>

    UCVTF  <Sd>, <Wn>, #<fbits>

</div>

###### Encoding for the 64-bit to single-precision variant

(FEAT_FP) Applies when `(sf == '1' && ftype == '00')`

<div>

    UCVTF  <Sd>, <Xn>, #<fbits>

</div>

###### Encoding for the 32-bit to double-precision variant

(FEAT_FP) Applies when `(sf == '0' && ftype == '01')`

<div>

    UCVTF  <Dd>, <Wn>, #<fbits>

</div>

###### Encoding for the 64-bit to double-precision variant

(FEAT_FP) Applies when `(sf == '1' && ftype == '01')`

<div>

    UCVTF  <Dd>, <Xn>, #<fbits>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘11’ && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
    if sf == ‘0’ && scale[5] == ‘0’ then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let intsize : integer{} = 32 << UInt(sf);
    let decode_fltsize : integer{} = 8 << UInt(ftype XOR ‘10’);
    let fracbits : integer = 64 - UInt(scale);
    let unsigned : boolean = TRUE;

</div>

###### Assembler Symbols

\<Hd\>  
<a href="" id="isa_ucvtf_float_fix_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_ucvtf_float_fix_wnorwzr">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<fbits\>  
<a href="" id="isa_ucvtf_float_fix_fbits">​</a>

For the “32-bit to double-precision”, “32-bit to half-precision”, and “32-bit to single-precision” variants: is the number of bits after the binary point in the fixed-point source, in the range 1 to 32, encoded as 64 minus “scale”.

<a href="" id="isa_ucvtf_float_fix_fbits__3">​</a>

For the “64-bit to double-precision”, “64-bit to half-precision”, and “64-bit to single-precision” variants: is the number of bits after the binary point in the fixed-point source, in the range 1 to 64, encoded as 64 minus “scale”.

<!-- -->

\<Xn\>  
<a href="" id="isa_ucvtf_float_fix_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Sd\>  
<a href="" id="isa_ucvtf_float_fix_sd">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_ucvtf_float_fix_dd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merge : boolean = IsMerging(FPCR());
    let fltsize : integer{} = if merge then 128 else decode_fltsize;
    var fltval : bits(fltsize) = if merge then V{fltsize}(d) else Zeros{fltsize};
    let intval : bits(intsize) = X{intsize}(n);
    fltval[0+:decode_fltsize] = FixedToFP{decode_fltsize, intsize}(intval, fracbits, unsigned,
                                                                   FPCR(), rounding);
    V{fltsize}(d) = fltval;

</div>
