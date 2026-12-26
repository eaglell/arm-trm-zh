##### ​A1.3.3 System registers

##### A1.3.3 System registers

System registers provide control and status information of architected features.

The System registers use a standard naming format: \<register_name\>.\<bit_field_name\> to identify specific registers as well as control and status bits within a register.

Bits can also be described by their numerical position in the form \<register_name\>\[x:y\] or the generic form bits\[x:y\].

In addition, in AArch64 state, most register names include the lowest Exception level that can access the register as a suffix to the register name:

- \<register_name\>\_ELx, where x is 0, 1, 2, or 3.

For information about Exception levels, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj">Exception levels</a>.

The System registers comprise:

- The following registers that are described in this Manual:

  - General system control registers.

  - Debug registers.

  - RAS registers.

  - Generic Timer registers.

  - Optionally, Performance Monitor registers.

  - Optionally, the Activity Monitors registers.

  - Optionally, the Scalable Vector Extension registers.

  - Optionally, in Armv9, Trace System registers.

- Optionally, one or more of the following groups of registers that are defined in other Arm architecture specifications:

  - Trace System registers, as defined in the *Arm<sup>®</sup> Embedded Trace Macrocell Architecture Specification, ETMv4*.

  - *Generic Interrupt Controller* (GIC) System registers, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-3-System-registers?lang=en#cacfgdgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-3-Arm-architectural-concepts/-A1-3-3-System-registers?lang=en#cacfgdgh">The Arm Generic Interrupt Controller System registers</a>.

<!-- -->

For information about the AArch64 System registers, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64">AArch64 System Register Descriptions</a>.

For information about the AArch32 System registers, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 System Register Descriptions</a>.

###### A1.3.3.1 The Arm Generic Interrupt Controller System registers

From version 3 of the Arm Generic Interrupt Controller architecture, GICv3, the GIC architecture specification defines a System register interface to some of its functionality. The System register summaries in this Manual include these registers, see:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#babibbhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#babibbhf">About the GIC System registers</a>, for more information about the AArch64 GIC System registers.
- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#cihedeae" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#cihedeae">About the GIC System registers</a>, for more information about the AArch32 GIC System registers.

<!-- -->

These sections give only short overviews of the GIC System registers. For more information, including descriptions of the registers, see the *Arm<sup>®</sup> Generic Interrupt Controller Architecture Specification, GIC architecture version 3 and version 4* (ARM IHI 0069) and *Arm<sup>®</sup> Generic Interrupt Controller Architecture Specification, GIC architecture version 5* (ARM IHI 111701).

> #### Note
>
> The programmers’ model for earlier versions of the GIC architecture is wholly memory-mapped.
