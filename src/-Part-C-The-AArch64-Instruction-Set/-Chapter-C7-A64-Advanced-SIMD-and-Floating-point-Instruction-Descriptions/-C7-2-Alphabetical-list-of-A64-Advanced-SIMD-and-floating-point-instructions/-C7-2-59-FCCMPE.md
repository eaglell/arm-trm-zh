##### ​C7.2.59
FCCMPE

##### C7.2.59 FCCMPE

Floating-point conditional signaling compare (scalar)

This instruction, if the condition passes, has the following behavior:

- This instruction compares the two SIMD&FP source register values and writes the result to the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{N, Z, C, V} flags.
- This instruction raises an Invalid Operation floating-point exception if either or both of the operands is any type of NaN.
- This instruction can generate a floating-point exception. Depending on the settings in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-8-FPCR--Floating-point-Control-Register?lang=en#reg_aarch64_fpcr">FPCR</a>, the exception results in either a flag being set in <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-10-FPSR--Floating-point-Status-Register?lang=en#reg_aarch64_fpsr">FPSR</a> or a synchronous exception being generated. For more information, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-9-Floating-point-exceptions-and-exception-traps?lang=en#beijddag">Floating-point exceptions and exception traps</a>.

If the condition does not pass, then the comparison is not performed and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.{N, Z, C, V} flags are set to the flag bit specifier.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89da9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89da9" />

</div>

###### Encoding for the Half-precision variant

(FEAT_FP16) Applies when `(ftype == '11')`

<div>

    FCCMPE  <Hn>, <Hm>, #<nzcv>, <cond>

</div>

###### Encoding for the Single-precision variant

(FEAT_FP) Applies when `(ftype == '00')`

<div>

    FCCMPE  <Sn>, <Sm>, #<nzcv>, <cond>

</div>

###### Encoding for the Double-precision variant

(FEAT_FP) Applies when `(ftype == '01')`

<div>

    FCCMPE  <Dn>, <Dm>, #<nzcv>, <cond>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘11’ && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = 8 << UInt(ftype XOR ‘10’);
    let condition : bits(4) = cond;
    var flags : bits(4) = nzcv;

</div>

###### Assembler Symbols

\<Hn\>  
<a href="" id="isa_fccmpe_float_hn">​</a>

Is the 16-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Hm\>  
<a href="" id="isa_fccmpe_float_hm">​</a>

Is the 16-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<nzcv\>  
<a href="" id="isa_fccmpe_float_nzcv">​</a>

Is the flag bit specifier, an immediate in the range 0 to 15, giving the alternative state for the 4-bit NZCV condition flags, encoded in the “nzcv” field.

<!-- -->

\<cond\>  
<a href="" id="isa_fccmpe_float_cond_option">​</a>

Is one of the standard conditions, encoded in the standard way, and encoded in “cond”:

| **cond** | **\<cond\>** |
|----------|--------------|
| `0000`   | `EQ`         |
| `0001`   | `NE`         |
| `0010`   | `CS|HS`      |
| `0011`   | `CC|LO`      |
| `0100`   | `MI`         |
| `0101`   | `PL`         |
| `0110`   | `VS`         |
| `0111`   | `VC`         |
| `1000`   | `HI`         |
| `1001`   | `LS`         |
| `1010`   | `GE`         |
| `1011`   | `LT`         |
| `1100`   | `GT`         |
| `1101`   | `LE`         |
| `1110`   | `AL`         |
| `1111`   | `NV`         |

<!-- -->

\<Sn\>  
<a href="" id="isa_fccmpe_float_sn__3">​</a>

Is the 32-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_fccmpe_float_sm">​</a>

Is the 32-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_fccmpe_float_dn__2">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_fccmpe_float_dm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let operand1 : bits(datasize) = V{datasize}(n);
    let operand2 : bits(datasize) = V{datasize}(m);
    if ConditionHolds(condition) then
        let signal_all_nans : boolean = TRUE;
        flags = FPCompare{datasize}(operand1, operand2, signal_all_nans, FPCR());
    end;
    PSTATE.[N,Z,C,V] = flags;

</div>

###### Operational Information

The IEEE 754 standard specifies that the result of a comparison is precisely one of \<, ==, \>, or unordered. If either or both of the operands is a NaN, they are unordered, and all three of (Operand1 \< Operand2), (Operand1 == Operand2), and (Operand1 \> Operand2) are false. An unordered comparison sets the PSTATE condition flags to N=0, Z=0, C=1, and V=1.

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.
