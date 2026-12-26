#### ​G5.13 Address translation instructions

#### G5.13 Address translation instructions

The System register encoding space includes encodings for instructions that either:

- Translate a *virtual address* (VA) to a *physical address* (PA).

- Translate a *virtual address* (VA) to an *intermediate physical address* (IPA).

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions/-K14-5-10-Address-translation-System-instructions?lang=en#register_functional_index_aarch32_address_translation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-5-Functional-index-of-AArch32-registers-and-System-instructions/-K14-5-10-Address-translation-System-instructions?lang=en#register_functional_index_aarch32_address_translation">Address translation System instructions</a> summarizes these instructions.

When using the Short-descriptor translation table format, all translations performed by these instructions take account of TEX remap when this is enabled, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-3-Short-descriptor-format-memory-region-attributes--with-TEX-remap?lang=en#beibejbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-7-Memory-region-attributes/-G5-7-3-Short-descriptor-format-memory-region-attributes--with-TEX-remap?lang=en#beibejbe">Short-descriptor format memory region attributes, with TEX remap</a>.

An address translation instruction that executes successfully returns the output address, a PA or an IPA, in the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-121-PAR--Physical-Address-Register?lang=en#reg_aarch32_par">PAR</a>. This is a 64-bit register that can hold addresses of up to 40 bits.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether the address translation instructions return the values held in a TLB or the result of a translation table walk. Therefore, Arm recommends that these instructions are not used at a time when the TLB entries might be different from the underlying translation tables held in memory.

The following sections give more information about these instructions:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-1-Address-translation-instruction-naming-and-operation-summary?lang=en#beibabfh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-1-Address-translation-instruction-naming-and-operation-summary?lang=en#beibabfh">Address translation instruction naming and operation summary</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-2-Encoding-and-availability-of-the-address-translation-instructions?lang=en#beihbdba" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-2-Encoding-and-availability-of-the-address-translation-instructions?lang=en#beihbdba">Encoding and availability of the address translation instructions</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-3-Determining-the-PAR-format?lang=en#beijhiig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-3-Determining-the-PAR-format?lang=en#beijhiig">Determining the PAR format</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-4-Handling-of-faults-and-aborts-during-an-address-translation-instruction?lang=en#beiijafd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-13-Address-translation-instructions/-G5-13-4-Handling-of-faults-and-aborts-during-an-address-translation-instruction?lang=en#beiijafd">Handling of faults and aborts during an address translation instruction</a>.
