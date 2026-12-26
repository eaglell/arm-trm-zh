##### ​C8.2.474
MOV (SIMD&FP scalar, unpredicated)

##### C8.2.474 MOV (SIMD&FP scalar, unpredicated)

Move indexed element or SIMD&FP scalar to vector (unpredicated)

This instruction unconditionally broadcasts the SIMD&FP scalar into each element of the destination vector. This instruction is unpredicated.

This is an alias of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi">DUP (indexed)</a>. This means:

- The encodings in this description are named to match the encodings of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi">DUP (indexed)</a>.
- The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi">DUP (indexed)</a> gives the operational pseudocode, any <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, and any operational information for this instruction.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a098?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a098" />

</div>

###### Encoding

<div>

    MOV  <Zd>.<T>, <V><n>

</div>

is equivalent to

<div>

    DUP  <Zd>.<T>, <Zn>.<T>[0]

</div>

and is the preferred disassembly when `BitCount(imm2::tsz) == 1`.

###### Encoding

<div>

    MOV  <Zd>.<T>, <Zn>.<T>[<imm>]

</div>

is equivalent to

<div>

    DUP  <Zd>.<T>, <Zn>.<T>[<imm>]

</div>

and is the preferred disassembly when `BitCount(imm2::tsz) > 1`.

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_mov_dup_z_zi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_mov_dup_z_zi_t__33">​</a>

Is the size specifier, encoded in “tsz”:

| **tsz** | **\<T\>**  |
|---------|------------|
| `00000` | `RESERVED` |
| `xxxx1` | `B`        |
| `xxx10` | `H`        |
| `xx100` | `S`        |
| `x1000` | `D`        |
| `10000` | `Q`        |

<!-- -->

\<V\>  
<a href="" id="isa_mov_dup_z_zi_v__8">​</a>

Is a width specifier, encoded in “tsz”:

| **tsz** | **\<V\>**  |
|---------|------------|
| `00000` | `RESERVED` |
| `xxxx1` | `B`        |
| `xxx10` | `H`        |
| `xx100` | `S`        |
| `x1000` | `D`        |
| `10000` | `Q`        |

<!-- -->

\<n\>  
<a href="" id="isa_mov_dup_z_zi_n__6">​</a>

Is the number \[0-31\] of the source SIMD&FP register, encoded in the “Zn” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_mov_dup_z_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_mov_dup_z_zi_imm__47">​</a>

Is the immediate index, in the range 0 to one less than the number of elements in 512 bits, encoded in “imm2:tsz”.

###### Operation

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi">DUP (indexed)</a> gives the operational pseudocode for this instruction.

###### Operational Information

The description of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-133-DUP--indexed-?lang=en#isa_dup_z_zi">DUP (indexed)</a> gives the operational information for this instruction.
