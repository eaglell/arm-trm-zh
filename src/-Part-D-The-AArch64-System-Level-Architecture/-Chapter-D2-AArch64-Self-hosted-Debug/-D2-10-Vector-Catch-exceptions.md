#### ​D2.10 Vector Catch exceptions

#### D2.10 Vector Catch exceptions

Vector Catch exceptions are not generated in AArch64 translation regimes.

> #### Note
>
> This means that they are never taken to EL1 using AArch64 and are supported only if at least EL1 using AArch32 is supported.

A debugger that is executing in EL2 using AArch64 can route Vector Catch exceptions to EL2 using AArch64. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-2-Routing-debug-exceptions?lang=en#d2beicggig" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-2-Routing-debug-exceptions?lang=en#d2beicggig">Routing debug exceptions</a>.

<a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-152-AArch64-VectorCatchException?lang=en#asl_func_aarch64_vectorcatchexception_1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-152-AArch64-VectorCatchException?lang=en#asl_func_aarch64_vectorcatchexception_1"><code>AArch64_VectorCatchException</code></a>`()` is called to generate a Vector Catch exception.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions?lang=en#g2bcgjgbcc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-10-Vector-Catch-exceptions?lang=en#g2bcgjgbcc">Vector Catch exceptions</a> describes Vector Catch exceptions.
