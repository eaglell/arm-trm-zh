#### ​I1.1 Supported access sizes and
Endianness

#### I1.1 Supported access sizes and Endianness

The information in this section applies to all accesses to memory-mapped components of the Armv8 and later architectures, unless a register or component description explicitly states otherwise.

The memory access sizes that are supported by any peripheral are <span class="small">IMPLEMENTATION DEFINED</span> by the peripheral.

All memory-mapped components defined in the Arm architecture are little-endian.

An implementation of a memory-mapped component that is compatible with the Armv8 and later architectures supports the following access sizes:

- Word-aligned 32-bit accesses to access 32-bit registers.

- Doubleword-aligned 64-bit accesses to access 64-bit registers that are mapped to a doubleword-aligned pair of adjacent 32-bit registers.

- If any of the following apply, word-aligned 32-bit accesses to either half of a 64-bit register:

  - The system includes any component with direct memory access to the memory-mapped component which needs to access the component but does not support making 64-bit accesses.

  - The register is not at a doubleword-aligned address or not mapped to a contiguous 64-bit location.

  This includes, but is not limited to:

  - A PE that implements a 32-bit ISA that does not include 64-bit memory operations. For example, Armv8-M T32.

  - A Debug Access Port that cannot make 64-bit accesses.

  - A PE that supports AArch32 at any Exception level.

  <!-- -->

  Arm deprecates support for 32-bit accesses to either half of 64-bit registers.

  > #### Note
  >
  > Although AArch32 implementations might make 64-bit accesses for `LDP` and `STP` instructions, this is not architecturally required. To guarantee ordering of accesses, portable AArch32 software should use `LDR` and `STR`. For compatibility with such software, the memory-mapped component should treat the PE that supports AArch32 as not making 64-bit accesses using portable code.

  > #### Note
  >
  > Some memory-mapped components of the Arm architecture require support for word-aligned 32-bit accesses to either half of a 64-bit memory mapped register even if all components with direct memory access to the memory-mapped component support making 64-bit accesses. These include:
  >
  > - The memory-mapped interface to the external debug and CTI registers that are described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers?lang=en#cihcaddh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers?lang=en#cihcaddh">About the External Debug Registers</a>.
  >
  > - The memory-mapped interfaces to the Generic Timer registers that are described in <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb">System Level Implementation of the Generic Timer</a>.
  >
  > - When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32">FEAT_PMUv3_EXT32</a> is implemented, the memory-mapped interfaces to the Performance Monitors registers that are described in <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors?lang=en#cegdjdjd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors?lang=en#cegdjdjd">Recommended External Interface to the Performance Monitors</a>.
  >
  > - When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amu_ext32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amu_ext32">FEAT_AMU_EXT32</a> is implemented, the memory-mapped interfaces to the Activity Monitors registers that are described in <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact">Recommended External Interface to the Activity Monitors</a>.

- Doubleword-aligned 64-bit accesses to access 64-bit registers that are mapped to a doubleword-aligned pair of adjacent 32-bit locations.

Unless otherwise specified, all registers are only single-copy atomic at word granularity. This means that for 64-bit accesses to a 64-bit register, the system might generate a pair of 32-bit accesses. The order in which the two halves are accessed is not specified.

Support for the following memory access sizes is <span class="small">IMPLEMENTATION DEFINED</span> by the memory-mapped component:

- Byte accesses.

- Halfword accesses.

- Unaligned word accesses. These accesses are not word single-copy atomic.

- Unaligned doubleword accesses. These accesses are not doubleword single-copy atomic.

- Doubleword accesses to a pair of 32-bit locations that are not a doubleword-aligned pair that forms a 64-bit register.

- Quadword accesses or higher accesses.

- Exclusive accesses.

For unsupported accesses, it is <span class="small">IMPLEMENTATION DEFINED</span> and might be <span class="small">UNPREDICTABLE</span> whether:

- The access generates an External abort or not.

- The defined side-effects of a read occur or not. A read returns an <span class="small">IMPLEMENTATION DEFINED</span> value that might be <span class="small">UNKNOWN</span>.

- A write is ignored or sets the accessed register or registers to <span class="small">UNKNOWN</span> values.

- The access generates a fault handling interrupt or not.

Such accesses are often due to software faults. That is, software has accessed a location in a way that the component does not support. See also *Arm<sup>®</sup> Reliability, Availability, and Serviceability (RAS) System Architecture, for A-profile architecture* (ARM IHI 0100) for recommended behavior on accesses that constitute software faults.

For memory-mapped accesses from a PE that complies with an Arm architecture, the single-copy atomicity rules for the instruction, the type of instruction, and the type of memory that is accessed, determine the size of the access that is made by an instruction. <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-1-Supported-access-sizes-and-Endianness?lang=en#ex_babihffd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I1-Requirements-for-Memory-mapped-Components/-I1-1-Supported-access-sizes-and-Endianness?lang=en#ex_babihffd">Example I1-1</a> shows this.

> <span class="documents-figcap"> Example I1-1 Access sizes for memory-mapped accesses </span>
>
> <div>
>
> </div>
>
> Two Load Doubleword instructions that are made to consecutive doubleword-aligned locations generate a pair of single-copy atomic doubleword reads. However, if the accesses are made to Normal memory or Device-GRE memory they might appear as a single quadword access that is not supported by the peripheral.

The Arm architecture does not require the size of each element that is accessed by a multi-register load or store instruction to be identifiable by the memory system beyond the PE. Unless otherwise specified by the component, any access to a memory-mapped component of the Arm architecture is defined to be beyond the PE.

Software must use a Device-nGRE or stronger memory type, and only single register load and store instructions, to create memory accesses that are supported by the peripheral. For more information, see <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B2-The-AArch64-Application-Level-Memory-Model/-B2-10-Memory-types-and-attributes?lang=en#chddaiha">Memory types and attributes</a>.
