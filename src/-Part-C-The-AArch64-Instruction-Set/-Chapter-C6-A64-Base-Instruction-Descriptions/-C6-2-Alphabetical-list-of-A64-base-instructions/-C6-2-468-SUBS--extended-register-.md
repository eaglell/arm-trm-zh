##### ​C6.2.468
SUBS (extended register)

##### C6.2.468 SUBS (extended register)

Subtract extended and scaled register, setting flags

This instruction subtracts a sign-extended or zero-extended register value, followed by an optional left shift amount, from a register value, and writes the result to the destination register. The argument that is extended from the `<Rm>` register can be a byte, halfword, word, or doubleword. It updates the condition flags based on the result.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-95-CMP--extended-register-?lang=en#isa_cmp_subs_addsub_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-95-CMP--extended-register-?lang=en#isa_cmp_subs_addsub_ext">CMP (extended register)</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89929?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89929" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    SUBS  <Wd>, <Wn|WSP>, <Wm>{, <extend> {#<amount>}}

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    SUBS  <Xd>, <Xn|SP>, <R><m>{, <extend> {#<amount>}}

</div>

###### Decode for all variants of this encoding

<div>

    if imm3 IN {‘101’, ‘110’, ‘111’} then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let shift : integer{} = UInt(imm3) as integer{0..4};
    let datasize : integer{} = 32 << UInt(sf);
    let extend_type : ExtendType = DecodeRegExtend(option);

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_subs_addsub_ext_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\|WSP\>  
<a href="" id="isa_subs_addsub_ext_wnwsp_option__2">​</a>

Is the 32-bit name of the first source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_subs_addsub_ext_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<extend\>  
<a href="" id="isa_subs_addsub_ext_extend_option__6">​</a>

For the “32-bit” variant: is the extension to be applied to the second source operand, encoded in “option”:

| **option** | **\<extend\>** |
|------------|----------------|
| `000`      | `UXTB`         |
| `001`      | `UXTH`         |
| `010`      | `LSL|UXTW`     |
| `011`      | `UXTX`         |
| `100`      | `SXTB`         |
| `101`      | `SXTH`         |
| `110`      | `SXTW`         |
| `111`      | `SXTX`         |

If “Rn” is `'11111'` (WSP) and “option” is `'010'` then LSL is preferred, but may be omitted when “imm3” is `'000'`. In all other cases \<extend\> is required and must be UXTW when “option” is `'010'`.

<a href="" id="isa_subs_addsub_ext_extend_option__8">​</a>

For the “64-bit” variant: is the extension to be applied to the second source operand, encoded in “option”:

| **option** | **\<extend\>** |
|------------|----------------|
| `000`      | `UXTB`         |
| `001`      | `UXTH`         |
| `010`      | `UXTW`         |
| `011`      | `LSL|UXTX`     |
| `100`      | `SXTB`         |
| `101`      | `SXTH`         |
| `110`      | `SXTW`         |
| `111`      | `SXTX`         |

If “Rn” is `'11111'` (SP) and “option” is `'011'` then LSL is preferred, but may be omitted when “imm3” is `'000'`. In all other cases \<extend\> is required and must be UXTX when “option” is `'011'`.

<!-- -->

\<amount\>  
<a href="" id="isa_subs_addsub_ext_amount__4">​</a>

Is the left shift amount to be applied after extension in the range 0 to 4, defaulting to 0, encoded in the “imm3” field. It must be absent when \<extend\> is absent, is required when \<extend\> is LSL, and is optional when \<extend\> is present but not LSL.

<!-- -->

\<Xd\>  
<a href="" id="isa_subs_addsub_ext_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_subs_addsub_ext_xnsp_option__6">​</a>

Is the 64-bit name of the first source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<R\>  
<a href="" id="isa_subs_addsub_ext_r_option__2">​</a>

Is a width specifier, encoded in “option”:

| **option** | **\<R\>** |
|------------|-----------|
| `00x`      | `W`       |
| `010`      | `W`       |
| `x11`      | `X`       |
| `10x`      | `W`       |
| `110`      | `W`       |

<!-- -->

\<m\>  
<a href="" id="isa_subs_addsub_ext_rm_option">​</a>

Is the number \[0-30\] of the second general-purpose source register or the name ZR (31), encoded in the “Rm” field.

###### Alias Conditions

| **Alias**                 | **Is preferred when** |
|---------------------------|-----------------------|
| `CMP (extended register)` | `Rd == '11111'`       |

###### Operation

<div>

    let operand1 : bits(datasize) = if n == 31 then SP{datasize}() else X{datasize}(n);
    let operand2 : bits(datasize) = NOT ExtendReg{datasize}(m, extend_type, shift);
    var result : bits(datasize);
    var nzcv : bits(4);
    (result, nzcv) = AddWithCarry{datasize}(operand1, operand2, ‘1’);
    X{datasize}(d) = result;
    PSTATE.[N,Z,C,V] = nzcv;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
