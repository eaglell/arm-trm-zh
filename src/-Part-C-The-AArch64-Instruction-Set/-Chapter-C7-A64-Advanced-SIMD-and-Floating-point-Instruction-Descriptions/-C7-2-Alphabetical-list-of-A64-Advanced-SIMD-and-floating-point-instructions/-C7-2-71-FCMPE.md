##### ​C7.2.71
FCMPE

##### C7.2.71 FCMPE

Floating-point signaling compare (scalar)

This instruction compares the two SIMD&FP source register values, or the first SIMD&FP source register value and zero. It writes the result to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{N, Z, C, V} flags.

This instruction raises an Invalid Operation floating-point exception if either or both of the operands is any type of NaN.

This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f9c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f9c" />

</div>

###### Encoding for the Half-precision variant

(FEAT_FP16) Applies when `(ftype == '11' && opc == '10')`

<div>

    FCMPE  <Hn>, <Hm>

</div>

###### Encoding for the Half-precision, zero variant

(FEAT_FP16) Applies when `(ftype == '11' && Rm == '(00000)' && opc == '11')`

<div>

    FCMPE  <Hn>, #0.0

</div>

###### Encoding for the Single-precision variant

(FEAT_FP) Applies when `(ftype == '00' && opc == '10')`

<div>

    FCMPE  <Sn>, <Sm>

</div>

###### Encoding for the Single-precision, zero variant

(FEAT_FP) Applies when `(ftype == '00' && Rm == '(00000)' && opc == '11')`

<div>

    FCMPE  <Sn>, #0.0

</div>

###### Encoding for the Double-precision variant

(FEAT_FP) Applies when `(ftype == '01' && opc == '10')`

<div>

    FCMPE  <Dn>, <Dm>

</div>

###### Encoding for the Double-precision, zero variant

(FEAT_FP) Applies when `(ftype == '01' && Rm == '(00000)' && opc == '11')`

<div>

    FCMPE  <Dn>, #0.0

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘11’ && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);   // ignored when opc<0> == ‘1’
    let datasize : integer{} = 8 << UInt(ftype XOR ‘10’);
    let signal_all_nans : boolean = TRUE;
    let cmp_with_zero : boolean = (opc[0] == ‘1’);

</div>

###### Assembler Symbols

\<Hn\>  
<a href="" id="isa_fcmpe_float_hn">​</a>

For the “Half-precision” variant: is the 16-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<a href="" id="isa_fcmpe_float_hn__2">​</a>

For the “Half-precision, zero” variant: is the 16-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Hm\>  
<a href="" id="isa_fcmpe_float_hm">​</a>

Is the 16-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_fcmpe_float_sn__3">​</a>

For the “Single-precision” variant: is the 32-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<a href="" id="isa_fcmpe_float_sn">​</a>

For the “Single-precision, zero” variant: is the 32-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_fcmpe_float_sm">​</a>

Is the 32-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_fcmpe_float_dn__2">​</a>

For the “Double-precision” variant: is the 64-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<a href="" id="isa_fcmpe_float_dn">​</a>

For the “Double-precision, zero” variant: is the 64-bit name of the SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_fcmpe_float_dm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(datasize) = if cmp_with_zero then FPZero{datasize}(‘0’) else V{datasize}(m);
    PSTATE.[N,Z,C,V] = FPCompare{datasize}(operand1, operand2, signal_all_nans, FPCR());

</div>

###### Operational Information

The IEEE 754 standard specifies that the result of a comparison is precisely one of \<, ==, \>, or unordered. If either or both of the operands is a NaN, they are unordered, and all three of (Operand1 \< Operand2), (Operand1 == Operand2), and (Operand1 \> Operand2) are false. An unordered comparison sets the PSTATE condition flags to N=0, Z=0, C=1, and V=1.

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.
