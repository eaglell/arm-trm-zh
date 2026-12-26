#### ​G2.7 Breakpoint Instruction exceptions

#### G2.7 Breakpoint Instruction exceptions

This section describes Breakpoint Instruction exceptions in an AArch32 translation regime.

> #### Note
>
> When the PE is executing in EL0 using AArch32 and EL1 is using AArch64, it is using the AArch64 EL1&0 translation regime. A T32 or A32 `BKPT` instruction executed at EL0 can generate a Breakpoint Instruction exception that is taken to an Exception level that is using AArch64. For more information about the handling of these exceptions, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions?lang=en#bcgiehag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-7-Breakpoint-Instruction-exceptions?lang=en#bcgiehag">Breakpoint Instruction exceptions</a>.

It contains the following subsections:

<div>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-1-About-Breakpoint-Instruction-exceptions?lang=en#bgbijdgb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-1-About-Breakpoint-Instruction-exceptions?lang=en#bgbijdgb">About Breakpoint Instruction exceptions</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-2-Breakpoint-instruction-in-the-T32-and-A32-instruction-sets?lang=en#bgbjebbj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-2-Breakpoint-instruction-in-the-T32-and-A32-instruction-sets?lang=en#bgbjebbj">Breakpoint instruction in the T32 and A32 instruction sets</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-3-BKPT-instructions-as-the-first-instruction-in-an-IT-block?lang=en#bgbcebej" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-3-BKPT-instructions-as-the-first-instruction-in-an-IT-block?lang=en#bgbcebej">BKPT instructions as the first instruction in an IT block</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-4-Exception-syndrome-information-and-preferred-return-address-for-a-BKPT-instruction?lang=en#bgbbbjad" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-4-Exception-syndrome-information-and-preferred-return-address-for-a-BKPT-instruction?lang=en#bgbbbjad">Exception syndrome information and preferred return address for a BKPT instruction</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-5-Pseudocode-description-of-Breakpoint-Instruction-exceptions?lang=en#bgbcgdgf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G2-AArch32-Self-hosted-Debug/-G2-7-Breakpoint-Instruction-exceptions/-G2-7-5-Pseudocode-description-of-Breakpoint-Instruction-exceptions?lang=en#bgbcgdgf">Pseudocode description of Breakpoint Instruction exceptions</a>

</div>
