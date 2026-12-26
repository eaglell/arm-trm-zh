#### ​G2.1 About self-hosted debug

#### G2.1 About self-hosted debug

Self-hosted debug supports debugging through the generation and handling of *debug exceptions*, that are taken using the Exception model described in:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model?lang=en#chdjhjjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model?lang=en#chdjhjjc">The AArch64 System Level Programmers’ Model</a>, if the exception is taken to AArch64 state.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model?lang=en#chdiehih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model?lang=en#chdiehih">The AArch32 System Level Programmers’ Model</a>, if the exception is taken to AArch32 state.

This section introduces some terms used in describing self-hosted debug, and then introduces the debug exceptions. See:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-1-About-self-hosted-debug/-G2-1-1-Definition-of-a-debugger-in-the-context-of-self-hosted-debug?lang=en#cegdihed" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-1-About-self-hosted-debug/-G2-1-1-Definition-of-a-debugger-in-the-context-of-self-hosted-debug?lang=en#cegdihed">Definition of a debugger in the context of self-hosted debug</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-1-About-self-hosted-debug/-G2-1-2-Context-ID-and-Process-ID?lang=en#cegcaecj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-1-About-self-hosted-debug/-G2-1-2-Context-ID-and-Process-ID?lang=en#cegcaecj">Context ID and Process ID</a>.
