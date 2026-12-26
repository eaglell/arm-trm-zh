#### ​G1.20 The AArch32 System register
interface

#### G1.20 The AArch32 System register interface

Most System registers are accessed using the instructions described in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-10-System-register-access-instructions?lang=en#chdbchcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F2-The-AArch32-Instruction-Sets-Overview/-F2-10-System-register-access-instructions?lang=en#chdbchcg">System register access instructions</a>. The System register interface provides access to those instructions, and:

- These registers are encoded using the parameters {`coproc`, `opc1`, `CRn`, `CRm`, `opc2`}, with permitted `coproc` values of `0b1110` and `0b1111`.

- Some of these encodings provide the AArch32 System instructions.

- To maintain compatibility with previous versions of the Arm architecture, the access controls for the AArch32 System registers include the access controls for AArch32 Advanced SIMD and floating-point functionality.

  > #### Note
  >
  > See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-4-Background-to-the-System-register-interface?lang=en#chdgbicf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-4-Background-to-the-System-register-interface?lang=en#chdgbicf">Background to the System register interface</a> for more information.

The following sections give more information about the AArch32 System register interface:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-1-System-registers-in-the-coproc----0b111x-encoding-space?lang=en#cachcjjh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-1-System-registers-in-the-coproc----0b111x-encoding-space?lang=en#cachcjjh">System registers in the coproc == <code>0b111x</code> encoding space</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-2-Access-to-System-registers?lang=en#chdhfgah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-2-Access-to-System-registers?lang=en#chdhfgah">Access to System registers</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-3-Access-controls-for-Advanced-SIMD-and-floating-point-functionality?lang=en#zabjhfcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-3-Access-controls-for-Advanced-SIMD-and-floating-point-functionality?lang=en#zabjhfcg">Access controls for Advanced SIMD and floating-point functionality</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-4-Background-to-the-System-register-interface?lang=en#chdgbicf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-20-The-AArch32-System-register-interface/-G1-20-4-Background-to-the-System-register-interface?lang=en#chdgbicf">Background to the System register interface</a>.
