#### ​G2.9 Watchpoint exceptions

#### G2.9 Watchpoint exceptions

This section describes Watchpoint exceptions in stage 1 of an AArch32 translation regime.

The PE is using an AArch32 translation regime when it is executing either:

- At EL1 or higher in an Exception level that is using AArch32.

- At EL0 using AArch32 when EL1 is using AArch32.

This section contains the following subsections:

<div>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-1-About-Watchpoint-exceptions?lang=en#g3bcgjjijb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-1-About-Watchpoint-exceptions?lang=en#g3bcgjjijb">About Watchpoint exceptions</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-2-Watchpoint-types-and-linking-of-watchpoints?lang=en#g3bcggeggb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-2-Watchpoint-types-and-linking-of-watchpoints?lang=en#g3bcggeggb">Watchpoint types and linking of watchpoints</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-3-Execution-conditions-for-which-a-watchpoint-generates-Watchpoint-exceptions?lang=en#g3bcggchfb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-3-Execution-conditions-for-which-a-watchpoint-generates-Watchpoint-exceptions?lang=en#g3bcggchfb">Execution conditions for which a watchpoint generates Watchpoint exceptions</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-4-Watchpoint-data-address-comparisons?lang=en#g3bcgfghff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-4-Watchpoint-data-address-comparisons?lang=en#g3bcgfghff">Watchpoint data address comparisons</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-5-Watchpoint-behavior-for-certain-instruction-classes?lang=en#babjgdbf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-5-Watchpoint-behavior-for-certain-instruction-classes?lang=en#babjgdbf">Watchpoint behavior for certain instruction classes</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-6-Watchpoint-usage-constraints?lang=en#g3bcgjdcfj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-6-Watchpoint-usage-constraints?lang=en#g3bcgjdcfj">Watchpoint usage constraints</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgdjedc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-7-Exception-syndrome-information--fault-address-information--and-preferred-return-address?lang=en#bcgdjedc">Exception syndrome information, fault address information, and preferred return address</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-8-Pseudocode-description-of-Watchpoint-exceptions-taken-from-AArch32-state?lang=en#cjaggicc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-9-Watchpoint-exceptions/-G2-9-8-Pseudocode-description-of-Watchpoint-exceptions-taken-from-AArch32-state?lang=en#cjaggicc">Pseudocode description of Watchpoint exceptions taken from AArch32 state</a>

</div>
