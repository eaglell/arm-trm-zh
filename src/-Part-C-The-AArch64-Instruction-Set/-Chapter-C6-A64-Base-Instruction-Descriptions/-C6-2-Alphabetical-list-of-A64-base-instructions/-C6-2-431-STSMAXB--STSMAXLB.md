##### ​C6.2.431
STSMAXB, STSMAXLB

##### C6.2.431 STSMAXB, STSMAXLB

Atomic signed maximum on byte, without return

This instruction atomically loads an 8-bit byte from memory, compares it against the value held in a register, and stores the larger value back to memory, treating the values as signed numbers.

- `STSMAXB` does not have release semantics.
- `STSMAXLB` stores to memory with release semantics, as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-6-Memory-barriers/-B2-6-10-Load-Acquire--Load-AcquirePC--and-Store-Release?lang=en#beihchef">Load-Acquire, Store-Release</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb">LDSMAXB, LDSMAXAB, LDSMAXALB, LDSMAXLB</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb">LDSMAXB, LDSMAXAB, LDSMAXALB, LDSMAXLB</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb">LDSMAXB, LDSMAXAB, LDSMAXALB, LDSMAXLB</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### Integer

###### (FEAT_LSE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b030?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b030" />

</div>

###### Encoding for the No memory ordering variant

Applies when `(R == '0')`

<div>

    STSMAXB  <Ws>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDSMAXB  <Ws>, WZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Encoding for the Release variant

Applies when `(R == '1')`

<div>

    STSMAXLB  <Ws>, [<Xn|SP>]

</div>

is equivalent to

<div>

    LDSMAXLB  <Ws>, WZR, [<Xn|SP>]

</div>

and is always the preferred disassembly.

###### Assembler Symbols

\<Ws\>  
<a href="" id="isa_stsmaxb_ldsmaxb_wsorwzr">​</a>

Is the 32-bit name of the general-purpose register holding the data value to be operated on with the contents of the memory location, encoded in the “Rs” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_stsmaxb_ldsmaxb_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb">LDSMAXB, LDSMAXAB, LDSMAXALB, LDSMAXLB</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-238-LDSMAXB--LDSMAXAB--LDSMAXALB--LDSMAXLB?lang=en#isa_ldsmaxb">LDSMAXB, LDSMAXAB, LDSMAXALB, LDSMAXLB</a> gives the operational information for this instruction.
