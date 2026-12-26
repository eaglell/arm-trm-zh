#### ​G7.3 Organization of registers in the (
coproc == 0b1111) encoding space

#### G7.3 Organization of registers in the ( `coproc` == `0b1111`) encoding space

For 32-bit accesses to the System registers in the (`coproc` == `0b1111`) encoding space, the ordered set of parameters {`CRn`, `opc1`, `CRm`, `opc2`} determine the register order. Within this ordering, the `CRn` value originally provided a functional grouping of these registers. As the number of System registers has increased this ordering has become less appropriate.

This document now:

- Groups the System registers in the (`coproc` == `0b1111`) encoding space by functional group, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions?lang=en#register_functional_index_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions?lang=en#register_functional_index_aarch32">Functional index of AArch32 registers and System instructions</a>.

- Describes all of the System registers for the AArch32 VMSA, in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 System Register Descriptions</a>.

- Gives additional information about the organization of the AArch32 VMSA System registers in the (`coproc` == `0b1111`) encoding space, in the remainder of this section.

<!-- -->

> #### Note
>
> Not all System registers introduced by architectural extensions are described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 System Register Descriptions</a>. For information about the System registers introduced by architectural extensions, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions?lang=en#cjaicehg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions?lang=en#cjaicehg">A-profile Architecture Extensions</a>.

This section presents information about the register ordering by {`CRn`, `opc1`, `CRm`, `opc2`}. It contains the following subsections:

<div>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#beicdcfh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#beicdcfh">System register summary for ( <code>coproc</code> == <code>0b1111</code>) encodings by CRn value</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#babdafjj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#babdafjj">Full list of AArch32 VMSA System registers in the ( <code>coproc</code> == <code>0b1111</code>) encoding space</a>

</div>

> #### Note
>
> The ordered listing of (`coproc` == `0b1111`) registers by the {`CRn`, `opc1`, `CRm`, `opc2`} encoding of the 32-bit registers is most likely to be useful to those implementing AArch32 state, and to those validating such implementations. However, otherwise, the grouping of registers by function is more logical.

In addition, the indexes in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index?lang=en#autogen_registers_register_alphabetic_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index?lang=en#autogen_registers_register_alphabetic_index">Registers Index</a> include all of the System registers.
