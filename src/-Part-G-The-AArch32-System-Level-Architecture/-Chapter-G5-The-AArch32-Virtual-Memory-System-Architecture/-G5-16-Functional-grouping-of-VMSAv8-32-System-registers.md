#### ​G5.16 Functional grouping of VMSAv8-32
System registers

#### G5.16 Functional grouping of VMSAv8-32 System registers

This section describes how the System registers in an VMSAv8-32 implementation divide into functional groups. The functional groups of AArch32 registers are:

- Special-purpose registers.

- VMSA-specific registers.

- ID registers.

- Performance monitors registers.

- Activity monitors registers.

- Debug registers.

- RAS registers.

- Generic timer registers.

- Cache maintenance System instructions.

- Address translation System instructions.

- TLB maintenance System instructions.

- Base System registers.

- Legacy feature registers and System instructions.

For a list of these functional groups and the registers in each group, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions?lang=en#register_functional_index_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions?lang=en#register_functional_index_aarch32">Functional index of AArch32 registers and System instructions</a>.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 System Register Descriptions</a> describes each of these registers.

> #### Note
>
> - The functional groups defined in this section mainly consist of the VMSAv8-32 System registers, but include some additional System registers.
>
> - Some registers belong to more than one functional group.

For other related information, see:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface?lang=en#zeibehhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface?lang=en#zeibehhd">The AArch32 System register interface</a> for general information about the access to the AArch32 System registers, including the main register access instructions `MRC` and `MCR`.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-15-About-the-System-registers-for-VMSAv8-32?lang=en#beicccif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-15-About-the-System-registers-for-VMSAv8-32?lang=en#beicccif">About the System registers for VMSAv8-32</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-2-Organization-of-registers-in-the---coproc----0b1110--encoding-space?lang=en#beiccahb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-2-Organization-of-registers-in-the---coproc----0b1110--encoding-space?lang=en#beiccahb">Organization of registers in the ( coproc == <code>0b1110</code> ) encoding space</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space?lang=en#beidajfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space?lang=en#beidajfe">Organization of registers in the ( coproc == <code>0b1111</code> ) encoding space</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers?lang=en#babcheac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers?lang=en#babcheac">About the AArch32 System registers</a>.

The register descriptions in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 System Register Descriptions</a>, assume you are familiar with these functional groups, and use conventions and other information from them without any explanation.
