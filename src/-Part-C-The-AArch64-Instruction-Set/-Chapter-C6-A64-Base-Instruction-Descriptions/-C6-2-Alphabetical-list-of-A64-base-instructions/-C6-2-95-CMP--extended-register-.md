##### ​C6.2.95
CMP (extended register)

##### C6.2.95 CMP (extended register)

Compare (extended register)

This instruction subtracts a sign-extended or zero-extended register value, followed by an optional left shift amount, from a register value. The argument that is extended from the `<Rm>` register can be a byte, halfword, word, or doubleword. It updates the condition flags based on the result, and discards the result.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext">SUBS (extended register)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext">SUBS (extended register)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext">SUBS (extended register)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ea4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ea4" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    CMP  <Wn|WSP>, <Wm>{, <extend> {#<amount>}}

</div>

is equivalent to

<div>

    SUBS  WZR, <Wn|WSP>, <Wm>{, <extend> {#<amount>}}

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    CMP  <Xn|SP>, <R><m>{, <extend> {#<amount>}}

</div>

is equivalent to

<div>

    SUBS  XZR, <Xn|SP>, <R><m>{, <extend> {#<amount>}}

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Wn\|WSP\>  
<a href="" id="isa_cmp_subs_addsub_ext_wnwsp_option__2">​</a>

Is the 32-bit name of the first source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_cmp_subs_addsub_ext_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<extend\>  
<a href="" id="isa_cmp_subs_addsub_ext_extend_option__6">​</a>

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

<a href="" id="isa_cmp_subs_addsub_ext_extend_option__8">​</a>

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
<a href="" id="isa_cmp_subs_addsub_ext_amount__4">​</a>

Is the left shift amount to be applied after extension in the range 0 to 4, defaulting to 0, encoded in the “imm3” field. It must be absent when \<extend\> is absent, is required when \<extend\> is LSL, and is optional when \<extend\> is present but not LSL.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_cmp_subs_addsub_ext_xnsp_option__6">​</a>

Is the 64-bit name of the first source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<R\>  
<a href="" id="isa_cmp_subs_addsub_ext_r_option__2">​</a>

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
<a href="" id="isa_cmp_subs_addsub_ext_rm_option">​</a>

Is the number \[0-30\] of the second general-purpose source register or the name ZR (31), encoded in the “Rm” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext">SUBS (extended register)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-468-SUBS--extended-register-?lang=en#isa_subs_addsub_ext">SUBS (extended register)</a> gives the operational information for this instruction.
