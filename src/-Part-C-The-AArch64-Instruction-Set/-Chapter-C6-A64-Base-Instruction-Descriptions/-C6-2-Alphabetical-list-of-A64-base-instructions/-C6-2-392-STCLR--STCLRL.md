##### ​C6.2.392
STCLR, STCLRL

##### C6.2.392 STCLR, STCLRL

Atomic bit clear on word or doubleword, without return

This instruction atomically loads a 32-bit word or 64-bit doubleword from memory, performs a bitwise AND with the complement of the value held in a register on it, and stores the result back to memory.

- `STCLR` does not have release semantics.
- `STCLRL` stores to memory with release semantics, as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr">LDCLR, LDCLRA, LDCLRAL, LDCLRL</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr">LDCLR, LDCLRA, LDCLRAL, LDCLRL</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr">LDCLR, LDCLRA, LDCLRAL, LDCLRL</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Integer

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a11b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a11b" />

</div>

###### Encoding for the 32-bit no memory ordering variant

Applies when `(size == '10' && R == '0')`

<div>

    STCLR  <Ws>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDCLR  <Ws>, WZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Encoding for the 32-bit release variant

Applies when `(size == '10' && R == '1')`

<div>

    STCLRL  <Ws>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDCLRL  <Ws>, WZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit no memory ordering variant

Applies when `(size == '11' && R == '0')`

<div>

    STCLR  <Xs>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDCLR  <Xs>, XZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Encoding for the 64-bit release variant

Applies when `(size == '11' && R == '1')`

<div>

    STCLRL  <Xs>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDCLRL  <Xs>, XZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_stclr_ldclr_wsorwzr">​</a>

Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_stclr_ldclr_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xs\>  
<a href="" id="isa_stclr_ldclr_xsorxzr__2">​</a>

Is the 64-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr">LDCLR, LDCLRA, LDCLRAL, LDCLRL</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-202-LDCLR--LDCLRA--LDCLRAL--LDCLRL?lang=en#isa_ldclr">LDCLR, LDCLRA, LDCLRAL, LDCLRL</a> gives the operational information for this instruction.
