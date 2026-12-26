##### ​C7.2.392
STR (register, SIMD&FP)

##### C7.2.392 STR (register, SIMD&FP)

Store SIMD&FP register (register offset)

This instruction stores a single SIMD&FP register to memory. The address that is used for the store is calculated from a base register value and an offset register value. The offset can be optionally shifted and extended.

Depending on the settings in the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> registers, and the current Security state and Exception level, an attempt to execute the instruction might be trapped.

This instruction is legal in Streaming SVE mode.

###### SIMD&FP registers

###### (FEAT_FP)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b37e?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b37e" />

</div>

###### Encoding for the 8-bit with extended register offset variant

Applies when `(size == '00' && opc == '00' && option != '011')`

<div>

    STR  <Bt>, [<Xn|SP>, (<Wm>|<Xm>), <extend> {<amount>}]

</div>

###### Encoding for the 8-bit with shifted register offset variant

Applies when `(size == '00' && opc == '00' && option == '011')`

<div>

    STR  <Bt>, [<Xn|SP>, <Xm>{, LSL <amount>}]

</div>

###### Encoding for the 16-bit variant

Applies when `(size == '01' && opc == '00')`

<div>

    STR  <Ht>, [<Xn|SP>, (<Wm>|<Xm>){, <extend> {<amount>}}]

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10' && opc == '00')`

<div>

    STR  <St>, [<Xn|SP>, (<Wm>|<Xm>){, <extend> {<amount>}}]

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11' && opc == '00')`

<div>

    STR  <Dt>, [<Xn|SP>, (<Wm>|<Xm>){, <extend> {<amount>}}]

</div>

###### Encoding for the 128-bit variant

Applies when `(size == '00' && opc == '10')`

<div>

    STR  <Qt>, [<Xn|SP>, (<Wm>|<Xm>){, <extend> {<amount>}}]

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_FP) then EndOfDecode(Decode_UNDEF); end;
    if option[1] == ‘0’ then EndOfDecode(Decode_UNDEF); end;         // sub-word index
    if opc[1] == ‘1’ && size != ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let scale : integer{} = if opc[1] == ‘1’ then 4 else UInt(size);
    let extend_type : ExtendType = DecodeRegExtend(option);
    let shift : integer{} = if S == ‘1’ then scale else 0;

</div>

###### Assembler Symbols

\<Bt\>  
<a href="" id="isa_str_reg_fpsimd_bt">​</a>

Is the 8-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_str_reg_fpsimd_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_str_reg_fpsimd_wmorwzr">​</a>

When `option<0>` is set to 0, is the 32-bit name of the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_str_reg_fpsimd_xmorxzr__2">​</a>

When `option<0>` is set to 1, is the 64-bit name of the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<extend\>  
<a href="" id="isa_str_reg_fpsimd_extend_option">​</a>

For the “8-bit with extended register offset” variant: is the index extend specifier, encoded in “option”:

| **option** | **\<extend\>** |
|------------|----------------|
| `010`      | `UXTW`         |
| `110`      | `SXTW`         |
| `111`      | `SXTX`         |

<a href="" id="isa_str_reg_fpsimd_extend_option__3">​</a>

For the “128-bit”, “16-bit”, “32-bit”, and “64-bit” variants: is the index extend/shift specifier, defaulting to LSL, and which must be omitted for the LSL option when \<amount\> is omitted, encoded in “option”:

| **option** | **\<extend\>** |
|------------|----------------|
| `010`      | `UXTW`         |
| `011`      | `LSL`          |
| `110`      | `SXTW`         |
| `111`      | `SXTX`         |

<!-- -->

\<amount\>  
<a href="" id="isa_str_reg_fpsimd_amount">​</a>

For the “8-bit with extended register offset” and “8-bit with shifted register offset” variants: is the index shift amount, it must be `#0`, encoded in “S” as 0 if omitted, or as 1 if present.

<a href="" id="isa_str_reg_fpsimd_amount_option__2">​</a>

For the “16-bit” variant: is the index shift amount, optional only when \<extend\> is not LSL. Where it is permitted to be optional, it defaults to \#0. It is encoded in “S”:

| **S** | **\<amount\>** |
|-------|----------------|
| `0`   | `#0`           |
| `1`   | `#1`           |

<a href="" id="isa_str_reg_fpsimd_amount_option__4">​</a>

For the “32-bit” variant: is the index shift amount, optional only when \<extend\> is not LSL. Where it is permitted to be optional, it defaults to \#0. It is encoded in “S”:

| **S** | **\<amount\>** |
|-------|----------------|
| `0`   | `#0`           |
| `1`   | `#2`           |

<a href="" id="isa_str_reg_fpsimd_amount_option__6">​</a>

For the “64-bit” variant: is the index shift amount, optional only when \<extend\> is not LSL. Where it is permitted to be optional, it defaults to \#0. It is encoded in “S”:

| **S** | **\<amount\>** |
|-------|----------------|
| `0`   | `#0`           |
| `1`   | `#3`           |

<a href="" id="isa_str_reg_fpsimd_amount_option">​</a>

For the “128-bit” variant: is the index shift amount, optional only when \<extend\> is not LSL. Where it is permitted to be optional, it defaults to \#0. It is encoded in “S”:

| **S** | **\<amount\>** |
|-------|----------------|
| `0`   | `#0`           |
| `1`   | `#4`           |

<!-- -->

\<Ht\>  
<a href="" id="isa_str_reg_fpsimd_ht">​</a>

Is the 16-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<St\>  
<a href="" id="isa_str_reg_fpsimd_st">​</a>

Is the 32-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Dt\>  
<a href="" id="isa_str_reg_fpsimd_dt">​</a>

Is the 64-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Qt\>  
<a href="" id="isa_str_reg_fpsimd_qt">​</a>

Is the 128-bit name of the SIMD&FP register to be transferred, encoded in the “Rt” field.

###### Shared Decode

<div>

    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = 8 << scale;
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = TRUE;

</div>

###### Operation

<div>

    AArch64_CheckFPEnabled();
    let offset : bits(64) = ExtendReg{64}(m, extend_type, shift);
    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescASIMD(MemOp_STORE, nontemporal, tagchecked,
                                                        privileged);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    address = AddressAdd(address, offset, accdesc);
    Mem{datasize}(address, accdesc) = V{datasize}(t);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
