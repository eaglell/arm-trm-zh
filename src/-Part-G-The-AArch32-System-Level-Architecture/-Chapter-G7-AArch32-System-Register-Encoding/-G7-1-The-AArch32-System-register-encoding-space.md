#### ​G7.1 The AArch32 System register encoding
space

#### G7.1 The AArch32 System register encoding space

The T32 and A32 instruction sets includes instructions that access the System register encoding space. These instructions provide:

- Access to *System registers*, including the debug registers, that provide system control, and system status information.

- The cache, branch predictor, and TLB maintenance instructions, and address translation instructions.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface?lang=en#zeibehhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface?lang=en#zeibehhd">The AArch32 System register interface</a> describes the instructions that provide access to these registers and instructions. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 System Register Descriptions</a> describes these registers and encodings.

When accessing 32-bit registers, or executing these instructions, entries in the encoding space are characterized by the parameter set {`coproc`, `CRn`, `opc1`, `CRm`, `opc2`}. This encoding space is defined only for the `coproc` values `0b1110` and `0b1111`.

> #### Note
>
> - When accessing 64-bit registers entries in the encoding space are characterized by the parameter set {`coproc`, `CRm`, `opc1`}, for the `coproc` values `0b1110` and `0b1111`. A `CRm` value in this parameter set is equivalent to a `CRn` value in the parameter set for accessing 32-bit registers.
>
> - <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-4-Background-to-the-System-register-interface?lang=en#chdgbicf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-4-Background-to-the-System-register-interface?lang=en#chdgbicf">Background to the System register interface</a> gives more information about this encoding model.

The following describe this encoding space:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-2-Organization-of-registers-in-the---coproc----0b1110--encoding-space?lang=en#beiccahb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-2-Organization-of-registers-in-the---coproc----0b1110--encoding-space?lang=en#beiccahb">Organization of registers in the ( coproc == <code>0b1110</code> ) encoding space</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space?lang=en#beidajfe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space?lang=en#beidajfe">Organization of registers in the ( coproc == <code>0b1111</code> ) encoding space</a>.
