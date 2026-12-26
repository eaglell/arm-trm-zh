##### ​C7.2.41
DUP (general)

##### C7.2.41 DUP (general)

Duplicate general-purpose register to vector

This instruction duplicates the contents of the source general-purpose register into a scalar or each element in a vector, and writes the result to the SIMD&FP destination register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Advanced SIMD

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a391?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a391" />

</div>

###### Encoding

<div>

    DUP  <Vd>.<T>, <R><n>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    if imm5 == ‘x0000’ then EndOfDecode(Decode_UNDEF); end;
    if imm5 == ‘x1000’ && Q == ‘0’ then EndOfDecode(Decode_UNDEF); end;
    let size : integer{} = LowestSetBitNZ(imm5[3:0]);
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    // imm5[4:size+1] is IGNORED
    let esize : integer{} = 8 << size;
    let datasize : integer{} = 64 << UInt(Q);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_dup_advsimd_gen_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_dup_advsimd_gen_t_option__5">​</a>

Is an arrangement specifier, encoded in “imm5:Q”:

| **imm5** | **Q** | **\<T\>**  |
|----------|-------|------------|
| `x0000`  | `x`   | `RESERVED` |
| `xxxx1`  | `0`   | `8B`       |
| `xxxx1`  | `1`   | `16B`      |
| `xxx10`  | `0`   | `4H`       |
| `xxx10`  | `1`   | `8H`       |
| `xx100`  | `0`   | `2S`       |
| `xx100`  | `1`   | `4S`       |
| `x1000`  | `0`   | `RESERVED` |
| `x1000`  | `1`   | `2D`       |

<!-- -->

\<R\>  
<a href="" id="isa_dup_advsimd_gen_r_option__3">​</a>

Is the width specifier for the general-purpose source register, encoded in “imm5”:

| **imm5** | **\<R\>**  |
|----------|------------|
| `x0000`  | `RESERVED` |
| `xxxx1`  | `W`        |
| `xxx10`  | `W`        |
| `xx100`  | `W`        |
| `x1000`  | `X`        |

Unspecified bits in “imm5” are ignored but should be set to zero by an assembler.

<!-- -->

\<n\>  
<a href="" id="isa_dup_advsimd_gen_rn_option__2">​</a>

Is the number \[0-30\] of the general-purpose source register or ZR (31), encoded in the “Rn” field.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let element : bits(esize) = X{esize}(n);
    let elements : integer{} = datasize DIV esize;
    var result : bits(datasize);
    for e = 0 to elements-1 do
        result = SetElem{datasize, esize}(result, e, element);
    end;
    V{datasize}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
