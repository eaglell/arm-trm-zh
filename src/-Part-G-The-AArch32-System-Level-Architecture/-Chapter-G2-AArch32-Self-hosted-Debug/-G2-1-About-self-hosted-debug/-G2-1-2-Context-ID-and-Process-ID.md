##### ​G2.1.2 Context ID and Process ID

##### G2.1.2 Context ID and Process ID

In AArch32 state, the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr">CONTEXTIDR</a> identifies the current *Context ID*, that is used by:

- The debug logic, for breakpoint and watchpoint matching.

- Implemented trace logic, to identify the current process.

When using the Long-descriptor translation table format, the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr">CONTEXTIDR</a> has a single field, PROCID, that is defined as the *Process Identifier* (Process ID).

Therefore, in AArch64 state, the Context ID and Process ID are identical when using this translation table format.

When using the Short-descriptor translation table format:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr">CONTEXTIDR</a>\[31:0\] defines the Context ID, that is used for breakpoint and watchpoint matching.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr">CONTEXTIDR</a>\[31:8\] defines the Process ID.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-28-CONTEXTIDR--Context-ID-Register?lang=en#reg_aarch32_contextidr">CONTEXTIDR</a>\[7:0\] define the ASID. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-8-Translation-Lookaside-Buffers/-G5-8-1-Global-and-process-specific-translation-table-entries?lang=en#chdeghgf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-8-Translation-Lookaside-Buffers/-G5-8-1-Global-and-process-specific-translation-table-entries?lang=en#chdeghgf">Global and process-specific translation table entries</a>. This means that, when using the Short-descriptor translation table format, the ASID is always bits\[7:0\] of the Context ID.
