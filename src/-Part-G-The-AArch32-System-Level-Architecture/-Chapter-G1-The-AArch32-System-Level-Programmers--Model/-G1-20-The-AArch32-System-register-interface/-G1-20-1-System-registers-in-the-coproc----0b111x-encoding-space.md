##### ​G1.20.1 System registers in the
coproc == 0b111x encoding space

##### G1.20.1 System registers in the `coproc == 0b111x` encoding space

In AArch32 state:

- The `coproc == 0b1110` encoding space is reserved for the configuration and control of:

  - Debug features, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers?lang=en#aarch32_debug_system_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers?lang=en#aarch32_debug_system_registers">Debug System registers</a>.

  - Trace features, see the *Embedded Trace Macrocell Architecture Specification*.

  - Identification registers for the Trivial Jazelle implementation, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-12-Instruction-set-states/-G1-12-2-Unimplemented-instruction-sets?lang=en#cihgiege" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-12-Instruction-set-states/-G1-12-2-Unimplemented-instruction-sets?lang=en#cihgiege">Trivial implementation of the Jazelle extension</a>.

- The `coproc == 0b1111` encoding space is reserved for the control and configuration of the PE, including architecture and feature identification. This means these encodings provide access to the System registers that control and return status information for PE operation.

For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 System Register Descriptions</a>.
