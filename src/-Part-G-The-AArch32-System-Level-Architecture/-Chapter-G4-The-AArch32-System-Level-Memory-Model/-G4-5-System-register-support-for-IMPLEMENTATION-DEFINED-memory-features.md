#### ​G4.5 System register support for
IMPLEMENTATION DEFINED memory features

#### G4.5 System register support for <span class="small">IMPLEMENTATION DEFINED</span> memory features

The VMSAv8-32 defines the following registers for describing <span class="small">IMPLEMENTATION DEFINED</span> features of the memory system:

- The TCM Type Register,<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-136-TCMTR--TCM-Type-Register?lang=en#reg_aarch32_tcmtr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-136-TCMTR--TCM-Type-Register?lang=en#reg_aarch32_tcmtr">TCMTR</a> must be implemented on any implementation where EL1 or above supports AArch32. The format of this register is <span class="small">IMPLEMENTATION DEFINED</span>.

- The System register encoding space with {`coproc` == `0b1111`, `CRn` == `c9`, `CRm` == {`c0`-`c2`, `c5`-`c7`}} is <span class="small">IMPLEMENTATION DEFINED</span> for all values of `opc2` and `opc1`. This space is reserved for branch predictor, cache and TCM functionality, for example maintenance, override behaviors and lockdown.

- In a VMSAv8-32 implementation, part of the System register encoding space with {`coproc` == `0b1111`, `CRn` == `c10`} is <span class="small">IMPLEMENTATION DEFINED</span> and reserved for TLB functionality, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-8-Translation-Lookaside-Buffers/-G5-8-4-TLB-lockdown?lang=en#chdhdeee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-8-Translation-Lookaside-Buffers/-G5-8-4-TLB-lockdown?lang=en#chdhdeee">TLB lockdown</a>.

- The System register encoding space with {`coproc` == `0b1111`, `CRn` == `c11`, `CRm` == {`c0`-`c8`, `c15`}} is <span class="small">IMPLEMENTATION DEFINED</span> for all values of `opc2` and `opc1`. This space is reserved for DMA operations to and from the TCMs.

In addition, the System register encoding space with {`coproc` == `0b1111`, `CRn` == `c15`}is reserved for <span class="small">IMPLEMENTATION DEFINED</span> registers, and can provide additional registers for the memory system. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space?lang=en#beidajfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space?lang=en#beidajfe">Organization of registers in the ( coproc == <code>0b1111</code> ) encoding space</a>.
