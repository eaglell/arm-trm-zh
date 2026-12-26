##### ​C6.2.96
CMP (immediate)

##### C6.2.96 CMP (immediate)

Compare (immediate)

This instruction subtracts an optionally-shifted immediate value from a register value. It updates the condition flags based on the result, and discards the result.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm">SUBS (immediate)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm">SUBS (immediate)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm">SUBS (immediate)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c2e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c2e" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    CMP  <Wn|WSP>, #<imm>{, <shift>}

</div>

is equivalent to

<div>

    SUBS  WZR, <Wn|WSP>, #<imm>{, <shift>}

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    CMP  <Xn|SP>, #<imm>{, <shift>}

</div>

is equivalent to

<div>

    SUBS  XZR, <Xn|SP>, #<imm>{, <shift>}

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Wn\|WSP\>  
<a href="" id="isa_cmp_subs_addsub_imm_wnwsp_option">​</a>

Is the 32-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_cmp_subs_addsub_imm_imm__17">​</a>

Is an unsigned immediate, in the range 0 to 4095, encoded in the “imm12” field.

<!-- -->

\<shift\>  
<a href="" id="isa_cmp_subs_addsub_imm_shift_option">​</a>

Is the optional left shift to apply to the immediate, defaulting to LSL \#0 and encoded in “sh”:

| **sh** | **\<shift\>** |
|--------|---------------|
| `0`    | `LSL #0`      |
| `1`    | `LSL #12`     |

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_cmp_subs_addsub_imm_xnsp_option__3">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm">SUBS (immediate)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-469-SUBS--immediate-?lang=en#isa_subs_addsub_imm">SUBS (immediate)</a> gives the operational information for this instruction.
