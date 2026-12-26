#### ​G2.10 Vector Catch exceptions

#### G2.10 Vector Catch exceptions

Arm deprecates the use of vector catch.

This section describes Vector Catch exceptions in stage 1 of an AArch32 translation regime.

The PE is using an AArch32 translation regime when it is executing either:

- At EL1 or higher in an Exception level that is using AArch32.

- At EL0 using AArch32 when EL1 is using AArch32.

> #### Note
>
> Vector Catch exceptions cannot be generated when the PE is using an AArch64 translation regime.

This section contains the following subsections:

<div>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-1-About-Vector-Catch-exceptions?lang=en#g2cjabheje" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-1-About-Vector-Catch-exceptions?lang=en#g2cjabheje">About Vector Catch exceptions</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#bcggcffb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-2-Exception-vectors-that-Vector-Catch-exceptions-can-be-enabled-for?lang=en#bcggcffb">Exception vectors that Vector Catch exceptions can be enabled for</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#bcgjdhih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-3-Generation-of-Vector-Catch-exceptions?lang=en#bcgjdhih">Generation of Vector Catch exceptions</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-4-Usage-constraints?lang=en#bcgeddad" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-4-Usage-constraints?lang=en#bcgeddad">Usage constraints</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-5-Exception-syndrome-information-and-preferred-return-address-for-a-Vector-Catch-exception?lang=en#bcgebigd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-5-Exception-syndrome-information-and-preferred-return-address-for-a-Vector-Catch-exception?lang=en#bcgebigd">Exception syndrome information and preferred return address for a Vector Catch exception</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-6-Pseudocode-description-of-Vector-Catch-exceptions?lang=en#bcghaedh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions/-G2-10-6-Pseudocode-description-of-Vector-Catch-exceptions?lang=en#bcghaedh">Pseudocode description of Vector Catch exceptions</a>

</div>
