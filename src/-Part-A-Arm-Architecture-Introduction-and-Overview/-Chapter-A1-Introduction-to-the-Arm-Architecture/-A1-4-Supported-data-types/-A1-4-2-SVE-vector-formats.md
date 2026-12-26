##### ​A1.4.2 SVE vector formats

##### A1.4.2 SVE vector formats

In an implementation that includes the AArch64 SVE instructions, an SVE register can hold one or more packed or unpacked elements, all of the same size and type. The combination of a register and an element size describes a vector of elements. The vector is considered to be a one-dimensional array of elements of the data type specified in the instruction. The number of elements in the vector is implied by the size of the data elements and the *Effective SVE vector length* of the register.

Vector element indexes are in the range 0 to (number of elements - 1). An index of 0 refers to bits 0 to (element size -1) of the vector.

For the definition of Effective SVE vector length, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-4-The-Scalable-Vector-Extension-and-Scalable-Matrix-Extension/-B1-4-2-Configurable-SVE-vector-lengths?lang=en#beijgdghi3">Configurable SVE vector lengths</a>.

###### A1.4.2.1 Scalable vector formats in AArch64 state

In AArch64 state, the SVE scalable vector registers can be referred to as Z*n*, where *n* is a value from 0 to 31.

The SVE scalable vector registers support the following data formats for loads, stores, and data-processing operations:

- Advanced SIMD data formats. Bits\[127:0\] of each Z*n* register hold the correspondingly numbered V*n* SIMD&FP register.

- A configurable-length vector of byte, halfword, word, doubleword, or quadword elements. See <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4">Figure A1-5</a>. Also see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beifadjbg4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beifadjbg4">Z0-Z31</a> in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model?lang=en#beibjcgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model?lang=en#beibjcgi">The AArch64 Application Level Programmers’ Model</a>.

The element sizes are defined in <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#tbl_caceiaeff3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#tbl_caceiaeff3">Table A1-3</a> with the vector format described as:

- Zn.{Q, D, S, H, B}.

| Mnemonic | Element size |
|----------|--------------|
| `B`      | 8 bits       |
| `H`      | 16 bits      |
| `S`      | 32 bits      |
| `D`      | 64 bits      |
| `Q`      | 128 bits     |

Table A1-3 SVE elements in AArch64 state

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-2-SVE-vector-formats?lang=en#fig_babdefcga4">Figure A1-5</a> shows the vector formats of an SVE scalable vector register containing:

- A configurable-length vector, where the *Effective SVE vector length* is 256 bits.

- A fixed-length 128-bit Advanced SIMD vector.

<div id="fig_babdefcga4" class="documents-fignone">

<div>

<span class="documents-figcap">Figure A1-5 SVE vectors, and Advanced SIMD vectors, in an SVE scalable vector register</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5d7?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5d7" alt="SVE vectors, and Advanced SIMD vectors, in an SVE scalable vector register" />

</div>
