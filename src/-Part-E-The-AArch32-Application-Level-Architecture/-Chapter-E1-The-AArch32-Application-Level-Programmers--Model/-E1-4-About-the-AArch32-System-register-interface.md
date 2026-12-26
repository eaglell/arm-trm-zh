#### ​E1.4 About the AArch32 System register
interface

#### E1.4 About the AArch32 System register interface

AArch32 state provides a System register encoding space, which is indexed by the parameter set {`coproc`, `opc1`, `CRn`, `CRm`, `opc2`}, and a set of System register access instructions. This encoding space is used for:

- System registers.

- System instructions, for:

  - Cache and branch predictor maintenance.

  - Address translation.

  - TLB maintenance.

  <!-- -->

This encoding space uses only the `coproc` values `0b111x`.

> #### Note
>
> The encoding space with `coproc` values `0b101x` is redefined to provide Advanced SIMD and floating-point functionality.

The `coproc` encodings provide access to System register encoding space as follows:

- The (`coproc` ==`0b1111`) encodings provide system control functionality, by providing access to System registers and System instructions. This includes architecture and feature identification, as well as control, status information and configuration support.

  The following sections give a general description of these encodings:

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-15-About-the-System-registers-for-VMSAv8-32?lang=en#beicccif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-15-About-the-System-registers-for-VMSAv8-32?lang=en#beicccif">About the System registers for VMSAv8-32</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space?lang=en#beidajfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space?lang=en#beidajfe">Organization of registers in the ( coproc == <code>0b1111</code> ) encoding space</a>.

  - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-16-Functional-grouping-of-VMSAv8-32-System-registers?lang=en#cbheafhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-16-Functional-grouping-of-VMSAv8-32-System-registers?lang=en#cbheafhd">Functional grouping of VMSAv8-32 System registers</a>.

  These encodings also provide:

  - The Performance Monitor System registers. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension?lang=en#babgefcf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension?lang=en#babgefcf">The Performance Monitors Extension</a>.
  - The Activity Monitors System registers. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D16-The-Activity-Monitors-Extension?lang=en#babhbbif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D16-The-Activity-Monitors-Extension?lang=en#babhbbif">The Activity Monitors Extension</a>.

  <!-- -->

- The (`coproc` ==`0b1110`) encodings provide access to additional registers, which support:

  - Debug, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug?lang=en#g2bcgefacd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug?lang=en#g2bcgefacd">AArch32 Self-hosted Debug</a>.

  - The Jazelle identification registers, see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-6-Jazelle-support?lang=en#cjacgbhi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-6-Jazelle-support?lang=en#cjacgbhi">Jazelle support</a>.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#babhgeeg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#babhgeeg"><span class="small">UNPREDICTABLE</span>, <span class="small">CONSTRAINED UNPREDICTABLE</span>, and <span class="small">UNDEFINED</span> behavior for AArch32 System register accesses</a> gives more information about permitted accesses to the System registers in AArch32 state.

Most functionality in the (`coproc` ==`0b111x`) encoding space cannot be accessed by software executing at EL0. This Manual clearly identifies those functions that can be accessed at EL0.

For more information:

- About this encoding space, including the naming of the parameters that index the space, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface?lang=en#zeibehhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface?lang=en#zeibehhd">The AArch32 System register interface</a>.

- About the System interface access instructions, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-10-System-register-access-instructions?lang=en#chdbchcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-10-System-register-access-instructions?lang=en#chdbchcg">System register access instructions</a>.
