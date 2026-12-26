##### ​C7.2.72
FCSEL

##### C7.2.72 FCSEL

Floating-point conditional select (scalar)

This instruction allows the SIMD&FP destination register to take the value from either one or the other of two SIMD&FP source registers. If the condition passes, the first SIMD&FP source register value is taken, otherwise the second SIMD&FP source register value is taken.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a36c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a36c" />

</div>

###### Encoding for the Half-precision variant

(FEAT_FP16) Applies when `(ftype == '11')`

<div>

    FCSEL  <Hd>, <Hn>, <Hm>, <cond>

</div>

###### Encoding for the Single-precision variant

(FEAT_FP) Applies when `(ftype == '00')`

<div>

    FCSEL  <Sd>, <Sn>, <Sm>, <cond>

</div>

###### Encoding for the Double-precision variant

(FEAT_FP) Applies when `(ftype == '01')`

<div>

    FCSEL  <Dd>, <Dn>, <Dm>, <cond>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘10’ then EndOfDecode(Decode_UNDEF); end;
    if ftype == ‘11’ && !IsFeatureImplemented(FEAT_FP16) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = 8 << UInt(ftype XOR ‘10’);
    let condition : bits(4) = cond;

</div>

###### Assembler Symbols

\<Hd\>  
<a href="" id="isa_fcsel_float_hd">​</a>

Is the 16-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Hn\>  
<a href="" id="isa_fcsel_float_hn">​</a>

Is the 16-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Hm\>  
<a href="" id="isa_fcsel_float_hm">​</a>

Is the 16-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<cond\>  
<a href="" id="isa_fcsel_float_cond_option">​</a>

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

\<Sd\>  
<a href="" id="isa_fcsel_float_sd">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_fcsel_float_sn__3">​</a>

Is the 32-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_fcsel_float_sm">​</a>

Is the 32-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_fcsel_float_dd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_fcsel_float_dn__2">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_fcsel_float_dm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “Rm” field.

###### Operation

<div>

    AArch64_CheckFPEnabled();
    var result : bits(datasize);
    let condition_holds : boolean = ConditionHolds(condition);
    result = if condition_holds then V{datasize}(n) else V{datasize}(m);
    V{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
