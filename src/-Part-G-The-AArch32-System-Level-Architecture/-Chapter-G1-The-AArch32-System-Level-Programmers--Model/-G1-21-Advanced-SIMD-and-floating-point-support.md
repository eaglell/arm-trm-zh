#### ​G1.21 Advanced SIMD and floating-point
support

#### G1.21 Advanced SIMD and floating-point support

<a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions?lang=en#cfieafeb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions?lang=en#cfieafeb">Advanced SIMD and floating-point instructions</a> introduces:

- The scalar floating-point instructions in the T32 and A32 instruction sets.

- The Advanced SIMD integer and floating-point vector instructions in the T32 and A32 instruction sets.

- The SIMD and floating-point register file, which can be viewed as:

  - Singleword registers S0 - S31.

  - Doubleword registers D0 - D31.

  - Quadword registers Q0 - Q15.

- The *Floating-Point Status and Control Register* (<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-55-FPSCR--Floating-Point-Status-and-Control-Register?lang=en#reg_aarch32_fpscr">FPSCR</a>).

- <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-8-Floating-point-exceptions-and-exception-traps?lang=en#cfihbhhd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-3-Advanced-SIMD-and-floating-point-instructions/-E1-3-8-Floating-point-exceptions-and-exception-traps?lang=en#cfihbhhd">Floating-point exceptions and exception traps</a>.

For more information about the System registers for the Advanced SIMD and floating-point operation, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-3-Advanced-SIMD-and-floating-point-System-registers?lang=en#cihbgbaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-3-Advanced-SIMD-and-floating-point-System-registers?lang=en#cihbgbaf">Advanced SIMD and floating-point System registers</a>. Software can interrogate these registers to discover the implemented Advanced SIMD and floating-point support.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-1-AArch32-implications-of-not-including-support-for-Advanced-SIMD-and-floating-point?lang=en#chddifaj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-1-AArch32-implications-of-not-including-support-for-Advanced-SIMD-and-floating-point?lang=en#chddifaj">AArch32 implications of not including support for Advanced SIMD and floating-point</a> summarizes the effects of not supporting these instructions, and the following subsections give more information about the Advanced SIMD and Floating-point support:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-2-Enabling-Advanced-SIMD-and-floating-point-support?lang=en#cihiddff">Enabling Advanced SIMD and floating-point support</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-3-Advanced-SIMD-and-floating-point-System-registers?lang=en#cihbgbaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-3-Advanced-SIMD-and-floating-point-System-registers?lang=en#cihbgbaf">Advanced SIMD and floating-point System registers</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-4-Context-switching-when-using-Advanced-SIMD-and-floating-point-functionality?lang=en#cihebebi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-21-Advanced-SIMD-and-floating-point-support/-G1-21-4-Context-switching-when-using-Advanced-SIMD-and-floating-point-functionality?lang=en#cihebebi">Context switching when using Advanced SIMD and floating-point functionality</a>.
