##### ​B2.9.3 Data endianness

##### B2.9.3 Data endianness

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>.E0E, configurable at EL1 or higher, determines the data endianness for execution at EL0. When the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{E2H, TGE} is {1, 1}, the control is from <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>.E0E.

The data size used for endianness conversions:

- Is the size of the data value that is loaded or stored for SIMD and floating-point register and general-purpose register loads and stores.

- Is the size of the data element that is loaded or stored for SIMD element and data structure loads and stores. For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#chdiiiag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#chdiiiag">Endianness in SIMD operations</a>.

> #### Note
>
> This means the Armv8 architecture introduces a requirement for 128-bit endian conversions.

###### B2.9.3.1 Instructions to reverse bytes in a general-purpose register, a SIMD and floating-point register, or an SVE scalable vector register

An application or device driver might have to interface to memory-mapped peripheral registers or shared memory structures that are not the same endianness as the internal data structures. Similarly, the endianness of the operating system might not match that of the peripheral registers or shared memory. In these cases, the PE requires an efficient method to transform explicitly the endianness of the data.

<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#tbl_chdcfhhe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#tbl_chdcfhhe">Table B2-1</a> shows the instructions that provide this functionality:

<div>

| Function                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | Instructions                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Notes                                          |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------|
| Reverse bytes in 32-bit word or words<a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#fn_tbl_chdcfhhe_a" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#fn_tbl_chdcfhhe_a"><sup>a</sup></a> | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-346-REV32?lang=en#isa_rev32_int" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-346-REV32?lang=en#isa_rev32_int">REV32</a>                                                                                                                         | For use with general-purpose registers         |
| Reverse bytes in whole register                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-344-REV?lang=en#isa_rev" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-344-REV?lang=en#isa_rev">REV</a>                                                                                                                                           | For use with general-purpose registers         |
| Reverse bytes in 16-bit halfwords                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-345-REV16?lang=en#isa_rev16_int" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-345-REV16?lang=en#isa_rev16_int">REV16</a>                                                                                                                         | For use with general-purpose registers         |
| Reverse elements in doublewords, vector                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-268-REV64?lang=en#isa_rev64_advsimd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C7-A64-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-C7-2-Alphabetical-list-of-A64-Advanced-SIMD-and-floating-point-instructions/-C7-2-268-REV64?lang=en#isa_rev64_advsimd">REV64</a> | For use with SIMD and floating-point registers |
| Reverse elements in words, vector                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-346-REV32?lang=en#isa_rev32_int" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-346-REV32?lang=en#isa_rev32_int">REV32</a>                                                                                                                         | For use with SIMD and floating-point registers |
| Reverse elements in halfwords, vector                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-345-REV16?lang=en#isa_rev16_int" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-345-REV16?lang=en#isa_rev16_int">REV16</a>                                                                                                                         | For use with SIMD and floating-point registers |
| Reverse bytes/halfwords/words within elements, predicated                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-553-REVB--REVH--REVW?lang=en#isa_revb_z_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-553-REVB--REVH--REVW?lang=en#isa_revb_z_z">REVB, REVH, REVW</a>                                                                                                              | For use with SVE scalable vector registers     |

Table B2-1 Byte reversal instructions

<div>

<span id="fn_tbl_chdcfhhe_a">a.</span> Can operate on multiple words.

</div>

</div>

###### B2.9.3.2 Endianness in SIMD operations

SIMD element load/store instructions transfer vectors of elements between memory and the SIMD and floating-point register file. An instruction specifies both the length of the transfer and the size of the data elements being transferred. This information is used to load and store data correctly in both big-endian and little-endian systems.

For example:

        LD1 {V0.4H}, [X1]

This loads a 64-bit register with four 16-bit values. The four elements appear in the register in array order, with the lowest indexed element fetched from the lowest address. The order of bytes in the elements depends on the endianness configuration, as shown in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#fig_chdjbdhb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-9-Endian-support/-B2-9-3-Data-endianness?lang=en#fig_chdjbdhb">Figure B2-3</a>. Therefore, the order of the elements in the registers is the same regardless of the endianness configuration.

<div id="fig_chdjbdhb" class="documents-fignone">

<div>

<span class="documents-figcap">Figure B2-3 SIMD byte order example</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b92?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b92" alt="SIMD byte order example" />

</div>

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1"><code>BigEndian</code></a>`()` pseudocode function determines the current endianness of the data.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse"><code>BigEndianReverse</code></a>`()` pseudocode function reverses the endianness of a bitstring.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1"><code>BigEndian</code></a>`()` and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse"><code>BigEndianReverse</code></a>`()` functions are defined in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode">A-profile Architecture Pseudocode</a>.

###### B2.9.3.3 Endianness in SVE operations

<div class="documents-inline-definition-list">

R <sub>VDGQK</sub>  
<div id="vdgqk">

Rules on byte and element order of SIMD load and store instructions apply to SVE load and store instructions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RFQJP</sub>  
<div id="rfqjp">

Additional rules apply to the data endianness of memory accesses performed by SVE load and store instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CNKCL</sub>  
<div id="cnkcl">

For predicated SVE vector element and structure load and store instructions, an endianness conversion is performed using the memory element access size. The size of the vector element is not used in endianness conversion.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QHXPL</sub>  
<div id="qhxpl">

For unpredicated SVE vector register load and store instructions, the vector byte elements are transferred in increasing element number order without any endianness conversion.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RWLXY</sub>  
<div id="rwlxy">

For unpredicated SVE predicate register load and store instructions, each 8 bits from the predicate are transferred as a byte in increasing element number order without any endianness conversion.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YGSBQ</sub>  
<div id="ygsbq">

When an SVE load instruction is executed, endianness conversion occurs before any sign-extension or zero-extension into a vector element.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KYRQW</sub>  
<div id="kyrqw">

When an SVE store instruction is executed, endianness conversion occurs after any truncation from the vector element to the memory element access size.

</div>

</div>
