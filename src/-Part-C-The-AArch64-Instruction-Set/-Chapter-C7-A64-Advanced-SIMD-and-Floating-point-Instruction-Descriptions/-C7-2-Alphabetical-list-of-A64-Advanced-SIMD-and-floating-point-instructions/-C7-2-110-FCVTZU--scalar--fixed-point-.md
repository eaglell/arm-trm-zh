##### ​C7.2.110
FCVTZU (scalar, fixed-point)

##### C7.2.110 FCVTZU (scalar, fixed-point)

Floating-point convert to unsigned fixed-point, rounding toward zero (scalar)

This instruction converts the floating-point value in the SIMD&FP source register to a 32-bit or 64-bit fixed-point unsigned integer using the Round towards Zero rounding mode, and writes the result to the general-purpose destination register.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a999?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a999" />

</div>

###### Encoding for the Half-precision to 32-bit variant

(FEAT_FP16) Applies when `(sf == '0' && ftype == '11')`

<div>

    FCVTZU  <Wd>, <Hn>, #<fbits>

</div>

###### Encoding for the Half-precision to 64-bit variant

(FEAT_FP16) Applies when `(sf == '1' && ftype == '11')`

<div>

    FCVTZU  <Xd>, <Hn>, #<fbits>

</div>

###### Encoding for the Single-precision to 32-bit variant

(FEAT_FP) Applies when `(sf == '0' && ftype == '00')`

<div>

    FCVTZU  <Wd>, <Sn>, #<fbits>

</div>

###### Encoding for the Single-precision to 64-bit variant

(FEAT_FP) Applies when `(sf == '1' && ftype == '00')`

<div>

    FCVTZU  <Xd>, <Sn>, #<fbits>

</div>

###### Encoding for the Double-precision to 32-bit variant

(FEAT_FP) Applies when `(sf == '0' && ftype == '01')`

<div>

    FCVTZU  <Wd>, <Dn>, #<fbits>

</div>

###### Encoding for the Double-precision to 64-bit variant

(FEAT_FP) Applies when `(sf == '1' && ftype == '01')`

<div>

    FCVTZU  <Xd>, <Dn>, #<fbits>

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

\<Wd\>  
<a href="" id="isa_fcvtzu_float_fix_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Hn\>  
<a href="" id="isa_fcvtzu_float_fix_hn__2">​</a>

Is the 16-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<fbits\>  
<a href="" id="isa_fcvtzu_float_fix_fbits__2">​</a>

For the “Double-precision to 32-bit”, “Half-precision to 32-bit”, and “Single-precision to 32-bit” variants: is the number of bits after the binary point in the fixed-point destination, in the range 1 to 32, encoded as 64 minus “scale”.

<a href="" id="isa_fcvtzu_float_fix_fbits__4">​</a>

For the “Double-precision to 64-bit”, “Half-precision to 64-bit”, and “Single-precision to 64-bit” variants: is the number of bits after the binary point in the fixed-point destination, in the range 1 to 64, encoded as 64 minus “scale”.

<!-- -->

\<Xd\>  
<a href="" id="isa_fcvtzu_float_fix_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_fcvtzu_float_fix_sn">​</a>

Is the 32-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_fcvtzu_float_fix_dn">​</a>

Is the 64-bit name of the SIMD&FP source register, encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let fltval : bits(decode_fltsize) = V{decode_fltsize}(n);
    X{intsize}(d) = FPToFixed{intsize, decode_fltsize}(fltval, fracbits, unsigned,
                                                       FPCR(), FPRounding_ZERO);

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
