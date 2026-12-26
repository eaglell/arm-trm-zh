##### ​D24.1.1 Reading the System register
descriptions

##### D24.1.1 Reading the System register descriptions

###### D24.1.1.1 Registers and register names

The title of each section in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64">AArch64 System Register Descriptions</a> refers to a register.

An AArch64 register is accessed using one of the functions <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-289-MRS?lang=en#isa_mrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-289-MRS?lang=en#isa_mrs"><code>MRS</code></a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-291-MSR--register-?lang=en#isa_msr_reg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-291-MSR--register-?lang=en#isa_msr_reg"><code>MSR (register)</code></a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm"><code>MSR (immediate)</code></a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-288-MRRS?lang=en#isa_mrrs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-288-MRRS?lang=en#isa_mrrs"><code>MRRS</code></a>, or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-292-MSRR?lang=en#isa_msrr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-292-MSRR?lang=en#isa_msrr"><code>MSRR</code></a>, using an encoding value.

The encoding value is associated with a mnemonic register name, which may not be the same as the name of the register. Tables listing all encodings, mnemonics and the register they access are found in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-2-Moves-to-and-from-debug-and-trace-System-registers/-D23-2-1-Instructions-for-accessing-debug-System-registers?lang=en#tbl_aarch64_register_encoding_table_mrsmsr_op010" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-2-Moves-to-and-from-debug-and-trace-System-registers/-D23-2-1-Instructions-for-accessing-debug-System-registers?lang=en#tbl_aarch64_register_encoding_table_mrsmsr_op010">Table D23-1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#tbl_aarch64_register_encoding_table_mrsmsr_mrrsmsrr_op011" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D23-AArch64-System-Register-Encoding/-D23-3-Moves-to-and-from-non-debug-System-registers--Special-purpose-registers/-D23-3-1-Instructions-for-accessing-non-debug-System-registers?lang=en#tbl_aarch64_register_encoding_table_mrsmsr_mrrsmsrr_op011">Table D23-2</a>.

Some registers can be accessed using multiple encodings.

For example:

- When virtualization is implemented, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-13-Virtualization-Host-Extensions/-D8-13-2-System-and-Special-purpose-register-redirection?lang=en#mdsec_system_and_special_purpose_register_redirection" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-13-Virtualization-Host-Extensions/-D8-13-2-System-and-Special-purpose-register-redirection?lang=en#mdsec_system_and_special_purpose_register_redirection">System and Special-purpose register redirection</a>.

- When there is an alias mnemonic, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-13-Virtualization-Host-Extensions/-D8-13-3-System-and-Special-purpose-register-aliasing?lang=en#mdsec_system_and_special_purpose_register_aliasing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-13-Virtualization-Host-Extensions/-D8-13-3-System-and-Special-purpose-register-aliasing?lang=en#mdsec_system_and_special_purpose_register_aliasing">System and Special-purpose register aliasing</a>.

- When a mnemonic accesses a register in an array of registers, for example <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-26-PMXEVCNTR-EL0--Performance-Monitors-Selected-Event-Count-Register?lang=en#reg_aarch64_pmxevcntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-26-PMXEVCNTR-EL0--Performance-Monitors-Selected-Event-Count-Register?lang=en#reg_aarch64_pmxevcntr_el0">PMXEVCNTR_EL0</a>.

###### D24.1.1.2 Register arrays and names

Arrays of registers are indicated by an `<n>` or `<m>` in the title of the register. These are a shortcut for referencing a number of registers with identical field layout. The index letter is considered to be replaced by a number for each individual register in the array.

There are several different ways for a register in an array to be associated with an encoding:

- The same number of encodings as there are registers in the array. The mnemonic will include an index letter, which may not be the same as the register array index letter, and the encodings will be represented in terms of that index letter. For example, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-10-PMEVCNTR-n---Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch32_pmevcntrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-4-Performance-Monitors-registers/-G8-4-10-PMEVCNTR-n---Performance-Monitors-Event-Count-Registers--n---0---30?lang=en#reg_aarch32_pmevcntrn">PMEVCNTR&lt;n&gt;</a>.

- One encoding for all registers in the array. Another register is used to select the register in the array to be accessed. For example, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-26-PMXEVCNTR-EL0--Performance-Monitors-Selected-Event-Count-Register?lang=en#reg_aarch64_pmxevcntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-26-PMXEVCNTR-EL0--Performance-Monitors-Selected-Event-Count-Register?lang=en#reg_aarch64_pmxevcntr_el0">PMXEVCNTR_EL0</a>.

- A group of encodings, used to access a subset of the register array, with another register used to select which bank of registers is accessed. For example, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0">SPMEVCNTR&lt;n&gt;_EL0</a>.

###### D24.1.1.3 Fieldset and field names

A register can have one or more fieldsets. Not all fieldsets have a fieldset name.

Each field in a fieldset has a field name. Generally, references to fields are of the form:

`<register_name>.<field_name>`

The pseudocode sometimes references a field in a named fieldset to distinguish between fields in different fieldsets. In these cases, the references are of the following form:

`<register_name>.<fieldset_name>.<field_name>`

###### D24.1.1.4 Multiple conditions in register fields, resets or accessors

Throughout the register descriptions, conditions are used to represent changes of behavior. If multiple conditions apply to the same item, they are not necessarily mutually exclusive. The conditions are ordered so that the first true condition applies, and no further conditions are considered.

###### D24.1.1.5 Direct register access

In the pseudocode representing access to a particular encoding, direct access to the register is represented by the `DirectRead<REG>()` and `DirectWrite<REG>()` functions, where `<REG>` is the name of the register:

- `DirectRead<REG>()` returns the architecturally visible value of the register, including any field-level access controls or conditional read constraints.

- `DirectWrite<REG>()` writes a value to the register, applying any field-level access controls or conditional write constraints to the value before it is written.

For example, a direct read and direct write of MDSCR_EL1 are represented as:

- `X{64}(t) = DirectReadMDSCR_EL1();`

- `DirectWriteMDSCR_EL1(X{64}(t));`

The accessibility pseudocode also represents the traps and redirections for read and write accesses. In most cases, much of the complexity of accessing a register lies in the trap and redirection logic, while the behavior of `DirectRead<REG>()` and `DirectWrite<REG>()` functions is relatively simple. In a few cases, there are more complex behaviors that would not be possible to represent on the register page, and these are documented in <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode?lang=en#chap_pseudocode">A-profile Architecture Pseudocode</a>.

###### D24.1.1.6 Fixed values and reserved values in the System registers

Some fields or bit ranges in registers are described as reserved, or have a fixed value.

For information on the glossary terms <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbagbeac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbagbeac">RAZ</a>, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbahedde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbahedde"><span class="small">RES0</span></a>, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbajfffg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbajfffg">RAO</a>, and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbadihjb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbadihjb"><span class="small">RES1</span></a>, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-2-Fixed-values-in-AArch64-instruction-and-System-register-descriptions?lang=en#beighhab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C2-About-the-A64-Instruction-Descriptions/-C2-2-General-information-about-the-A64-instruction-descriptions/-C2-2-2-Fixed-values-in-AArch64-instruction-and-System-register-descriptions?lang=en#beighhab">Fixed values in AArch64 instruction and System register descriptions</a>.

For information on the behavior of reserved values, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-34-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#ceghghji" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors/-K1-1-AArch32-CONSTRAINED-UNPREDICTABLE-behaviors/-K1-1-34-Reserved-values-in-System-and-memory-mapped-registers-and-translation-table-entries?lang=en#ceghghji">Reserved values in System and memory-mapped registers and translation table entries</a>.
