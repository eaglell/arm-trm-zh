##### ​A1.4.1 Advanced SIMD vector
formats

##### A1.4.1 Advanced SIMD vector formats

In an implementation that includes the Advanced SIMD instructions that operate on the SIMD&FP register file, a register can hold one or more packed elements, all of the same size and type. In AArch32 state, the combination of a register and a data type describes a vector of elements, where the number of elements in the vector is implied by the size of the data type and the size of the register. In AArch64 state, the explicit combination of a register, number of elements, and element size describes a vector of elements. The vector is considered to be a one-dimensional array of elements of the data type specified in the instruction.

Vector indices are in the range 0 to (number of elements - 1). An index of 0 refers to the least significant bits of the vector.

For more information on the Advanced SIMD and floating-point registers in AArch32 state, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#cfiebfgi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-1-The-SIMD-and-floating-point-register-file?lang=en#cfiebfgi">The SIMD and floating-point register file</a>.

###### A1.4.1.1 Advanced SIMD vector formats in AArch64 state

In AArch64 state, the SIMD&FP registers can be referred to as V*n*, where *n* is a value from 0 to 31.

The SIMD&FP registers support the following data formats for loads, stores, and data-processing operations:

- A single, scalar, element in the least significant bits of the register. See <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-2-Registers-in-AArch64-Execution-state?lang=en#beidccbc">Registers in AArch64 Execution state</a>.

- A 128-bit vector of byte, halfword, word, or doubleword elements. See <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai">Figure A1-1</a>.

- A 64-bit vector of byte, halfword, word, or doubleword elements. See <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babhigai">Figure A1-1</a>.

For vectors, the element sizes are defined in <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#tbl_cachajae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#tbl_cachajae">Table A1-1</a>, with the vector format described as:

- For a 128-bit vector: Vn.{2D, 4S, 8H, 16B}.

- For a 64-bit vector: Vn.{1D, 2S, 4H, 8B}.

| Mnemonic | Size    |
|----------|---------|
| `B`      | 8 bits  |
| `H`      | 16 bits |
| `S`      | 32 bits |
| `D`      | 64 bits |

Table A1-1 SIMD elements in AArch64 state

<div id="fig_babhigai" class="documents-fignone">

<div>

<span class="documents-figcap">Figure A1-1 SIMD vectors in AArch64 state</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f90?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f90" alt="SIMD vectors in AArch64 state" />

</div>

###### A1.4.1.2 Advanced SIMD vector formats in AArch32 state

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#tbl_babdgaej" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#tbl_babdgaej">Table A1-2</a> shows the available formats. Each instruction description specifies the data types that the instruction supports.

| Data type specifier | Meaning                                             |
|---------------------|-----------------------------------------------------|
| `.<size>`           | Any element of `<size>` bits                        |
| `.F<size>`          | Floating-point number of `<size>` bits              |
| `.I<size>`          | Signed or unsigned integer of `<size>` bits         |
| `.P<size>`          | Polynomial over {0, 1} of degree less than `<size>` |
| `.S<size>`          | Signed integer of `<size>` bits                     |
| `.U<size>`          | Unsigned integer of `<size>` bits                   |

Table A1-2 Advanced SIMD data types in AArch32 state

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-9-Polynomial-arithmetic-over--0--1-?lang=en#babdgbic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-9-Polynomial-arithmetic-over--0--1-?lang=en#babdgbic">Polynomial arithmetic over {0, 1}</a> describes the polynomial data type.

The `.F16` data type is the half-precision data type selected by the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>.AHP bit, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-3-Half-precision-floating-point-formats?lang=en#bhbcbhfd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-3-Half-precision-floating-point-formats?lang=en#bhbcbhfd">Half-precision floating-point formats</a>.

The `.F32` data type is the Arm standard single-precision floating-point data type, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-4-Single-precision-floating-point-format?lang=en#bgbebhjf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-4-Single-precision-floating-point-format?lang=en#bgbebhjf">Single-precision floating-point format</a>.

The instruction definitions use a data type specifier to define the data types appropriate to the operation. <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbcchd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbcchd">Figure A1-2</a> shows the hierarchy of the Advanced SIMD data types.

<div id="fig_babbcchd" class="documents-fignone">

<div>

<span class="documents-figcap">Figure A1-2 Advanced SIMD data type hierarchy in AArch32 state</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a837?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a837" alt="Advanced SIMD data type hierarchy in AArch32 state" />

</div>

For example, a multiply instruction must distinguish between integer and floating-point data types.

An integer multiply instruction that generates a double-width (long) result must specify the input data types as signed or unsigned. However, some integer multiply instructions use modulo arithmetic, and therefore do not have to distinguish between signed and unsigned inputs.

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbaeei" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbaeei">Figure A1-3</a> shows the Advanced SIMD vectors in AArch32 state.

> #### Note
>
> In AArch32 state, a pair of even and following odd numbered doubleword registers can be concatenated and treated as a single quadword register.

<div id="fig_babbaeei" class="documents-fignone">

<div>

<span class="documents-figcap">Figure A1-3 Advanced SIMD vectors in AArch32 state</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a803?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a803" alt="Advanced SIMD vectors in AArch32 state" />

</div>

The AArch32 general-purpose registers support vectors formats for use by the SIMD instructions in the Base instruction set. <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbejcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-4-Supported-data-types/-A1-4-1-Advanced-SIMD-vector-formats?lang=en#fig_babbejcf">Figure A1-4</a> shows these formats, that means that a general-purpose register can be treated as either 2 halfwords or 4 bytes.

<div id="fig_babbejcf" class="documents-fignone">

<div>

<span class="documents-figcap">Figure A1-4 Vector formatting in AArch32 state</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa61?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa61" alt="Vector formatting in AArch32 state" />

</div>
