##### ​C6.2.433
STSMIN, STSMINL

##### C6.2.433 STSMIN, STSMINL

Atomic signed minimum on word or doubleword, without return

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, compares it against the value held in a register, and stores the smaller value back to memory, treating the values as signed numbers.

- `STSMIN` does not have release semantics.
- `STSMINL` stores to memory with release semantics, as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin">LDSMIN, LDSMINA, LDSMINAL, LDSMINL</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin">LDSMIN, LDSMINA, LDSMINAL, LDSMINL</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin">LDSMIN, LDSMINA, LDSMINAL, LDSMINL</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Integer

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a3e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a3e" />

</div>

###### Encoding for the 32-bit no memory ordering variant

Applies when `(size == '10' && R == '0')`

<div>

    STSMIN  <Ws>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDSMIN  <Ws>, WZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Encoding for the 32-bit release variant

Applies when `(size == '10' && R == '1')`

<div>

    STSMINL  <Ws>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDSMINL  <Ws>, WZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit no memory ordering variant

Applies when `(size == '11' && R == '0')`

<div>

    STSMIN  <Xs>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDSMIN  <Xs>, XZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit release variant

Applies when `(size == '11' && R == '1')`

<div>

    STSMINL  <Xs>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDSMINL  <Xs>, XZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_stsmin_ldsmin_wsorwzr">​</a>

Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_stsmin_ldsmin_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_stsmin_ldsmin_xsorxzr__2">​</a>

Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin">LDSMIN, LDSMINA, LDSMINAL, LDSMINL</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-240-LDSMIN--LDSMINA--LDSMINAL--LDSMINL?lang=en#isa_ldsmin">LDSMIN, LDSMINA, LDSMINAL, LDSMINL</a> gives the operational information for this instruction.
