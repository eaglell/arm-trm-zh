##### ​E2.7.3 Data endianness

##### E2.7.3 Data endianness

The size of the data value that is loaded or stored is the size that is used for the purpose of endian conversion for floating-point, Advanced SIMD, and general-purpose register loads and stores.

<a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-7-Endian-support/-E2-7-3-Data-endianness?lang=en#tbl_chdgcfja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-7-Endian-support/-E2-7-3-Data-endianness?lang=en#tbl_chdgcfja">Table E2-3</a> shows the element sizes of all the load/store instructions, for all instruction sets.

<div>

| Instructions                                                                              | Element size                             |
|-------------------------------------------------------------------------------------------|------------------------------------------|
| `LDRB`, `LDREXB`, `LDRBT`, `LDRSB`, `LDRSBT`, `STRB`, `STREXB`, `STRBT`, `TBB`            | Byte                                     |
| `LDRH`, `LDREXH`, `LDRHT`, `LDRSH`, `LDRSHT`, `STRH`, `STREXH`, `STRHT`, `TBH`            | Halfword                                 |
| `LDR`, `LDRT`, `LDREX`, `STR`, `STRT`, `STREX`                                            | Word                                     |
| `LDRD`, `LDREXD`, `STRD`, `STREXD`                                                        | Word                                     |
| All forms of `LDM`, `PUSH`, `POP`, `RFE`, `SRS`, all forms of `STM`,                      | Word                                     |
| `LDC`, `STC`                                                                              | Word                                     |
| Forms of `VLDM`, `VLDR`, `VPOP`, `VPUSH`, `VSTM`, `VSTR` that transfer 32-bit S registers | Word                                     |
| Forms of `VLDM`, `VLDR`, `VPOP`, `VPUSH`, `VSTM`, `VSTR` that transfer 64-bit D registers | Doubleword                               |
| `VLD1`, `VLD2`, `VLD3`, `VLD4`, `VST1`, `VST2`, `VST3`, `VST4`                            | Element size of the Advanced SIMD access |

Table E2-3 Element size of load/store instructions

</div>

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-1-Accessing-PSTATE-fields?lang=en#cihjbhja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-1-Accessing-PSTATE-fields?lang=en#cihjbhja">CPSR</a>.E determines the data endianness.

The data size used for endianness conversions:

- Is the size of the data value that is loaded or stored for Advanced SIMD and floating-point register and general-purpose register loads and stores.

- Is the size of the data element that is loaded or stored for Advanced SIMD element and data structure loads and stores. For more information, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-7-Endian-support/-E2-7-3-Data-endianness?lang=en#cegddahe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-7-Endian-support/-E2-7-3-Data-endianness?lang=en#cegddahe">Endianness in Advanced SIMD</a>.

###### E2.7.3.1 Instructions to reverse bytes in registers

An application or device driver might have to interface to memory-mapped peripheral registers or shared memory structures that are not the same endianness as the internal data structures. Similarly, the endianness of the operating system might not match that of the peripheral registers or shared memory. In these cases, the PE requires an efficient method to transform explicitly the endianness of the data.

<a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-7-Endian-support/-E2-7-3-Data-endianness?lang=en#tbl_cegdjahh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-7-Endian-support/-E2-7-3-Data-endianness?lang=en#tbl_cegdjahh">Table E2-4</a> shows the instructions that provide this functionality in the T32 and A32 instruction sets.

<div>

| Function                                  | T32/A32 instruction | Notes                                                               |
|-------------------------------------------|---------------------|---------------------------------------------------------------------|
| Reverse bytes in whole register           | `REV`               | For use with general purpose registers                              |
| Reverse bytes in 16-bit halfwords         | `REV16`             | For use with general purpose registers                              |
| Reverse bytes in halfword and sign-extend | `REVSH`             | For use with general purpose registers                              |
| Reverse elements in doublewords, vector   | `VREV64`            | For use with registers in the SIMD and floating-point register file |
| Reverse elements in words, vector         | `VREV32`            | For use with registers in the SIMD and floating-point register file |
| Reverse elements in halfwords, vector     | `VREV16`            | For use with registers in the SIMD and floating-point register file |

Table E2-4 Byte reversal instructions

</div>

###### E2.7.3.2 Endianness in Advanced SIMD

Advanced SIMD element load/store instructions transfer vectors of elements between memory and the SIMD and floating-point register file. An instruction specifies both the length of the transfer and the size of the data elements being transferred. This information is used by the PE to load and store data correctly in both big-endian and little-endian systems.

Consider, for example, the A32 or T32 instruction:

        VLD1.16 {D0}, [R1]

This loads a 64-bit register with four 16-bit values. The four elements appear in the register in array order, with the lowest indexed element fetched from the lowest address. The order of bytes in the elements depends on the endianness configuration, as shown in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-7-Endian-support/-E2-7-3-Data-endianness?lang=en#fig_cegdbdba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-7-Endian-support/-E2-7-3-Data-endianness?lang=en#fig_cegdbdba">Figure E2-3</a>. Therefore, the order of the elements in the registers is the same regardless of the endianness configuration.

<div id="fig_cegdbdba" class="documents-fignone">

<div>

<span class="documents-figcap">Figure E2-3 Advanced SIMD byte order example for AArch32 state</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b20c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b20c" alt="Advanced SIMD byte order example for AArch32 state" />

</div>

For information about the alignment of Advanced SIMD instructions, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-6-Alignment-support?lang=en#aa32chdidcci" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E2-The-AArch32-Application-Level-Memory-Model/-E2-6-Alignment-support?lang=en#aa32chdidcci">Alignment support</a>.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1"><code>BigEndian</code></a>`()` pseudocode function determines the current endianness of the data.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse"><code>BigEndianReverse</code></a>`()` pseudocode function reverses the endianness of a bitstring.

The <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-404-BigEndian?lang=en#asl_func_bigendian_1"><code>BigEndian</code></a>`()` and <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-4-Shared-pseudocode/-J1-4-405-BigEndianReverse?lang=en#asl_shared_functions_memory_bigendianreverse"><code>BigEndianReverse</code></a>`()` functions are defined in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode">A-profile Architecture Pseudocode</a>.
