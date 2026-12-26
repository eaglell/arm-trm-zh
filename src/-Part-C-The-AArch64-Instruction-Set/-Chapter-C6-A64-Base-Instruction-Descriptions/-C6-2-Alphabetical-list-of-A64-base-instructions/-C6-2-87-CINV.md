##### ​C6.2.87
CINV

##### C6.2.87 CINV

Conditional invert

This instruction returns, in the destination register, the bitwise inversion of the value of the source register if the condition is TRUE, and otherwise returns the value of the source register.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv">CSINV</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv">CSINV</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv">CSINV</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa33?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa33" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    CINV  <Wd>, <Wn>, <invcond>

</div>

is equivalent to

<div>

    CSINV  <Wd>, <Wn>, <Wm>, <cond>

</div>

and is the preferred disassembly when `Rn == Rm`.

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    CINV  <Xd>, <Xn>, <invcond>

</div>

is equivalent to

<div>

    CSINV  <Xd>, <Xn>, <Xm>, <cond>

</div>

and is the preferred disassembly when `Rn == Rm`.

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_cinv_csinv_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_cinv_csinv_rmrn_option__3">​</a>

Is the 32-bit name of the general-purpose source register, encoded in the “Rn” and “Rm” fields.

<!-- -->

\<invcond\>  
<a href="" id="isa_cinv_csinv_cond_option__2">​</a>

Is one of the standard conditions, excluding AL and NV, encoded with its least significant bit inverted, and encoded in “cond”:

| **cond** | **\<invcond\>** | **Description**      |
|----------|-----------------|----------------------|
| `0000`   | `NE`            | Maps to `<cond>` EQ. |
| `0001`   | `EQ`            | Maps to `<cond>` NE. |
| `0010`   | `CC|LO`         | Maps to `<cond>` CS. |
| `0011`   | `CS|HS`         | Maps to `<cond>` CC. |
| `0100`   | `PL`            | Maps to `<cond>` MI. |
| `0101`   | `MI`            | Maps to `<cond>` PL. |
| `0110`   | `VC`            | Maps to `<cond>` VS. |
| `0111`   | `VS`            | Maps to `<cond>` VC. |
| `1000`   | `LS`            | Maps to `<cond>` HI. |
| `1001`   | `HI`            | Maps to `<cond>` LS. |
| `1010`   | `LT`            | Maps to `<cond>` GE. |
| `1011`   | `GE`            | Maps to `<cond>` LT. |
| `1100`   | `LE`            | Maps to `<cond>` GT. |
| `1101`   | `GT`            | Maps to `<cond>` LE. |

<!-- -->

\<Xd\>  
<a href="" id="isa_cinv_csinv_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_cinv_csinv_rmrn_option__4">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” and “Rm” fields.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv">CSINV</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-142-CSINV?lang=en#isa_csinv">CSINV</a> gives the operational information for this instruction.
