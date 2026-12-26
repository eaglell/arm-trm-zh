##### ​C6.2.97
CMP (shifted register)

##### C6.2.97 CMP (shifted register)

Compare (shifted register)

This instruction subtracts an optionally-shifted register value from a register value. It updates the condition flags based on the result, and discards the result.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift">SUBS (shifted register)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift">SUBS (shifted register)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift">SUBS (shifted register)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c0a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c0a" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    CMP  <Wn>, <Wm>{, <shift> #<amount>}

</div>

is equivalent to

<div>

    SUBS  WZR, <Wn>, <Wm>{, <shift> #<amount>}

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    CMP  <Xn>, <Xm>{, <shift> #<amount>}

</div>

is equivalent to

<div>

    SUBS  XZR, <Xn>, <Xm>{, <shift> #<amount>}

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Wn\>  
<a href="" id="isa_cmp_subs_addsub_shift_wnorwzr__3">​</a>

Is the 32-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_cmp_subs_addsub_shift_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<shift\>  
<a href="" id="isa_cmp_subs_addsub_shift_shift_option__2">​</a>

Is the optional shift type to be applied to the second source operand, defaulting to LSL and encoded in “shift”:

| **shift** | **\<shift\>** |
|-----------|---------------|
| `00`      | `LSL`         |
| `01`      | `LSR`         |
| `10`      | `ASR`         |
| `11`      | `RESERVED`    |

<!-- -->

\<amount\>  
<a href="" id="isa_cmp_subs_addsub_shift_amount__5">​</a>

For the “32-bit” variant: is the shift amount, in the range 0 to 31, defaulting to 0 and encoded in the “imm6” field.

<a href="" id="isa_cmp_subs_addsub_shift_amount__6">​</a>

For the “64-bit” variant: is the shift amount, in the range 0 to 63, defaulting to 0 and encoded in the “imm6” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_cmp_subs_addsub_shift_xnorxzr__12">​</a>

Is the 64-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_cmp_subs_addsub_shift_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift">SUBS (shifted register)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-470-SUBS--shifted-register-?lang=en#isa_subs_addsub_shift">SUBS (shifted register)</a> gives the operational information for this instruction.
