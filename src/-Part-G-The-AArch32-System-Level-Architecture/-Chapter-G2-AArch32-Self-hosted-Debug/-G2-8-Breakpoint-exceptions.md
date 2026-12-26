#### ​G2.8 Breakpoint exceptions

#### G2.8 Breakpoint exceptions

This section describes Breakpoint exceptions in stage 1 of an AArch32 translation regime.

The PE is using an AArch32 translation regime when it is executing either:

- At EL1 or higher in an Exception level that is using AArch32.

- At EL0 using AArch32 when EL1 is using AArch32.

This section contains the following subsections:

<div>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-1-About-Breakpoint-exceptions?lang=en#bgbcjhdj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-1-About-Breakpoint-exceptions?lang=en#bgbcjhdj">About Breakpoint exceptions</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-2-Breakpoint-types-and-linking-of-breakpoints?lang=en#bgbbcedi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-2-Breakpoint-types-and-linking-of-breakpoints?lang=en#bgbbcedi">Breakpoint types and linking of breakpoints</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-3-Execution-conditions-for-which-a-breakpoint-generates-Breakpoint-exceptions?lang=en#bgbighid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-3-Execution-conditions-for-which-a-breakpoint-generates-Breakpoint-exceptions?lang=en#bgbighid">Execution conditions for which a breakpoint generates Breakpoint exceptions</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-4-Breakpoint-instruction-address-comparisons?lang=en#cjadcfgd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-4-Breakpoint-instruction-address-comparisons?lang=en#cjadcfgd">Breakpoint instruction address comparisons</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-5-Breakpoint-context-comparisons?lang=en#bgbjbhja" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-5-Breakpoint-context-comparisons?lang=en#bgbjbhja">Breakpoint context comparisons</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-6-Using-breakpoints?lang=en#bgbfedcj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-6-Using-breakpoints?lang=en#bgbfedcj">Using breakpoints</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-7-Exception-syndrome-information-and-preferred-return-address-for-a-Breakpoint-exception?lang=en#bgbedbgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-7-Exception-syndrome-information-and-preferred-return-address-for-a-Breakpoint-exception?lang=en#bgbedbgh">Exception syndrome information and preferred return address for a Breakpoint exception</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-8-Pseudocode-description-of-Breakpoint-exceptions-taken-from-AArch32-state?lang=en#bgbifbbj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-8-Breakpoint-exceptions/-G2-8-8-Pseudocode-description-of-Breakpoint-exceptions-taken-from-AArch32-state?lang=en#bgbifbbj">Pseudocode description of Breakpoint exceptions taken from AArch32 state</a>

</div>
