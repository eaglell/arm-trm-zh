##### ​G5.11.5 External abort on a translation
table walk

##### G5.11.5 External abort on a translation table walk

An External abort on a translation table walk can be either synchronous or asynchronous. For more information on External aborts, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-6-External-aborts?lang=en#beifajif" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-6-External-aborts?lang=en#beifajif">External aborts</a>.

An External abort on a translation table walk is reported:

- If the External abort is synchronous, using:

  - A synchronous Prefetch Abort exception if the translation table walk is for an instruction fetch.

  - A synchronous Data Abort exception if the translation table walk is for a data access.

- If the External abort is asynchronous, using an SError exception, which is taken as an asynchronous Data Abort exception.

If an implementation reports the error in the translation table walk asynchronously from executing the instruction whose instruction fetch or memory access caused the translation table walk, these aborts behave essentially as interrupts. The aborts are masked when <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.A is set to 1, otherwise they are reported using the Data Abort exception.

###### G5.11.5.1 Behavior of External aborts on a translation table walk caused by address translation instructions

The address translation instructions summarized in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions/-K14-5-10-Address-translation-System-instructions?lang=en#register_functional_index_aarch32_address_translation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions/-K14-5-10-Address-translation-System-instructions?lang=en#register_functional_index_aarch32_address_translation">Address translation System instructions</a> require translation table walks. An External abort can occur in the translation table walk. The abort generates a Data Abort exception, and can be synchronous or asynchronous. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-4-Handling-of-faults-and-aborts-during-an-address-translation-instruction?lang=en#beiijafd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-4-Handling-of-faults-and-aborts-during-an-address-translation-instruction?lang=en#beiijafd">Handling of faults and aborts during an address translation instruction</a>.
