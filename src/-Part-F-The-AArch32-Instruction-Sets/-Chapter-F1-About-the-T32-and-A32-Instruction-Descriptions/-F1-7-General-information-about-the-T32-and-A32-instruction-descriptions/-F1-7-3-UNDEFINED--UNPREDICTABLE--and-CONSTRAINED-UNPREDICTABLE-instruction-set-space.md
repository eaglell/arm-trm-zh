##### ​F1.7.3 UNDEFINED,
UNPREDICTABLE, and CONSTRAINED
UNPREDICTABLE instruction set space

##### F1.7.3 <span class="small">UNDEFINED</span>, <span class="small">UNPREDICTABLE</span>, and <span class="small">CONSTRAINED UNPREDICTABLE</span> instruction set space

An attempt to execute an unallocated instruction results in either:

- Unpredictable behavior. The instruction is described as <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span>.

  From the introduction of Armv8-A, the architecturally <span class="small">UNPREDICTABLE</span> behavior in AArch32 state is greatly reduced. Most cases that earlier versions of the architecture describe as <span class="small">UNPREDICTABLE</span> become either:

  - <span class="small">CONSTRAINED UNPREDICTABLE</span>, meaning the architecture defines a limited range of permitted behaviors.

  - Fully predictable.

  For more information, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> Behaviors</a>.

- An Undefined Instruction exception. The instruction is described as <span class="small">UNDEFINED</span>.

An instruction is <span class="small">UNDEFINED</span> if it is declared as <span class="small">UNDEFINED</span> in an instruction description, or in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding?lang=en#t32_encoding_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding?lang=en#t32_encoding_index">T32 Instruction Set Encoding</a> or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding?lang=en#a32_encoding_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding?lang=en#a32_encoding_index">A32 Instruction Set Encoding</a>.

An instruction is <span class="small">UNPREDICTABLE</span> only if:

- It is declared as <span class="small">UNPREDICTABLE</span> in an instruction description or in <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding?lang=en#t32_encoding_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding?lang=en#t32_encoding_index">T32 Instruction Set Encoding</a> or <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding?lang=en#a32_encoding_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F4-A32-Instruction-Set-Encoding?lang=en#a32_encoding_index">A32 Instruction Set Encoding</a>, and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> Behaviors</a> does not redefine the behavior as <span class="small">CONSTRAINED UNPREDICTABLE</span>.

- The pseudocode for that encoding does not indicate that a different special case applies, and a bit marked (0) or (1) in the encoding diagram of an instruction is not 0 or 1 respectively. In most cases, Armv8 makes these cases <span class="small">CONSTRAINED UNPREDICTABLE</span>, as described in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-9-SBZ-or-SBO-fields-T32-and-A32-in-instructions?lang=en#ceggcdbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-9-SBZ-or-SBO-fields-T32-and-A32-in-instructions?lang=en#ceggcdbg">SBZ or SBO fields T32 and A32 in instructions</a>.

Unless otherwise specified, T32 and A32 instructions provided as part of an architectural extension, or by an optional feature of the architecture, are <span class="small">UNDEFINED</span> in an implementation that does not include that extension or feature.

> #### Note
>
> Examples of where this rule applies are:
>
> - The instructions provided by the Cryptographic Extension.
>
> - The System instructions that provide access to the System registers of the <span class="small">OPTIONAL</span> Performance Monitors Extension.
>
> - The Advanced SIMD and floating-point instructions.

For more information about <span class="small">UNDEFINED</span>, <span class="small">UNPREDICTABLE</span>, and <span class="small">CONSTRAINED UNPREDICTABLE</span> instruction behavior, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-17-AArch32-state-exception-descriptions/-G1-17-1-Undefined-Instruction-exception?lang=en#cihcdfgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-17-AArch32-state-exception-descriptions/-G1-17-1-Undefined-Instruction-exception?lang=en#cihcdfgc">Undefined Instruction exception</a>.
