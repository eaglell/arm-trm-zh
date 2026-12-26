##### ​C7.2.21
BIC (vector, immediate)

##### C7.2.21 BIC (vector, immediate)

Bitwise bit clear (vector, immediate)

This instruction reads each vector element from the destination SIMD&FP register, performs a bitwise AND between each result and the complement of an immediate constant, places the result into a vector, and writes the vector to the destination SIMD&FP register.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

###### Shifted immediate

###### (FEAT_AdvSIMD)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af34?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af34" />

</div>

###### Encoding for the 16-bit variant

Applies when `(cmode == '10x1')`

<div>

    BIC  <Vd>.<T>, #<imm8>{, LSL #<amount>}

</div>

###### Encoding for the 32-bit variant

Applies when `(cmode == '0xx1')`

<div>

    BIC  <Vd>.<T>, #<imm8>{, LSL #<amount>}

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_AdvSIMD) then EndOfDecode(Decode_UNDEF); end;
    let rd : integer = UInt(Rd);
    let datasize : integer{} = 64 << UInt(Q);
    let imm64 : bits(64) = AdvSIMDExpandImm(op, cmode, a::b::c::d::e::f::g::h);
    let imm : bits(datasize) = Replicate{datasize}(imm64);

</div>

###### Assembler Symbols

\<Vd\>  
<a href="" id="isa_bic_advsimd_imm_vd__2">​</a>

Is the name of the SIMD&FP register, encoded in the “Rd” field.

<!-- -->

\<T\>  
<a href="" id="isa_bic_advsimd_imm_t_option__4">​</a>

For the “16-bit” variant: is an arrangement specifier, encoded in “Q”:

| **Q** | **\<T\>** |
|-------|-----------|
| `0`   | `4H`      |
| `1`   | `8H`      |

<a href="" id="isa_bic_advsimd_imm_t_option__8">​</a>

For the “32-bit” variant: is an arrangement specifier, encoded in “Q”:

| **Q** | **\<T\>** |
|-------|-----------|
| `0`   | `2S`      |
| `1`   | `4S`      |

<!-- -->

\<imm8\>  
<a href="" id="isa_bic_advsimd_imm_a_b_c_d_e_f_g_h">​</a>

Is an 8-bit immediate encoded in “a:b:c:d:e:f:g:h”. For details of the range of constants available and the encoding of `<imm8>`, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-3-Modified-immediate-constants-in-A64-Advanced-SIMD-instructions?lang=en#modified_immediate_constants_in_a64advsimd_fp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-3-Modified-immediate-constants-in-A64-Advanced-SIMD-instructions?lang=en#modified_immediate_constants_in_a64advsimd_fp">Modified immediate constants in A64 Advanced SIMD instructions</a>.

<!-- -->

\<amount\>  
<a href="" id="isa_bic_advsimd_imm_amount_option__10">​</a>

For the “16-bit” variant: is the shift amount encoded in “cmode\<1\>”:

| **cmode\<1\>** | **\<amount\>** |
|----------------|----------------|
| `0`            | `0`            |
| `1`            | `8`            |

defaulting to 0 if LSL is omitted.

<a href="" id="isa_bic_advsimd_imm_amount_option__8">​</a>

For the “32-bit” variant: is the shift amount encoded in “cmode\<2:1\>”:

| **cmode\<2:1\>** | **\<amount\>** |
|------------------|----------------|
| `00`             | `0`            |
| `01`             | `8`            |
| `10`             | `16`           |
| `11`             | `24`           |

defaulting to 0 if LSL is omitted.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    let operand : bits(datasize) = V{datasize}(rd);
    V{datasize}(rd) = operand AND NOT imm;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
