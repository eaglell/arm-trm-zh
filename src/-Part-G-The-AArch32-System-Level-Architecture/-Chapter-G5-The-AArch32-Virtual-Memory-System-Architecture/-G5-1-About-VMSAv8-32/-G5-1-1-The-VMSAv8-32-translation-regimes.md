##### ​G5.1.1 The VMSAv8-32 translation
regimes

##### G5.1.1 The VMSAv8-32 translation regimes

As introduced in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-1-About-VMSAv8-32?lang=en#chddjgcg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-1-About-VMSAv8-32?lang=en#chddjgcg">Address translation mappings</a>, a translation regime maps an input VA to the corresponding PA, using one or two stages of translation. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-1-About-VMSAv8-32/-G5-1-1-The-VMSAv8-32-translation-regimes?lang=en#fig_chdcfbha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-1-About-VMSAv8-32/-G5-1-1-The-VMSAv8-32-translation-regimes?lang=en#fig_chdcfbha">Figure G5-1</a> shows the VMSAv8-32 translation regimes, and their associated translation stages and the Exception levels from which they are controlled.

<div id="fig_chdcfbha" class="documents-fignone">

<div>

<span class="documents-figcap">Figure G5-1 VMSAv8-32 translation regimes, and associated control</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b071?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b071" alt="VMSAv8-32 translation regimes, and associated control" />

</div>

> #### Note
>
> Conceptually, a translation regime that has only a stage 1 address translation is equivalent to a regime with a fixed, flat stage 2 mapping from IPA to PA.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-7-Security-state--Exception-levels--and-AArch32-execution-privilege/-G1-7-1-Limited-use-of-Privilege-level-in-AArch32-state?lang=en#chdifaab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-7-Security-state--Exception-levels--and-AArch32-execution-privilege/-G1-7-1-Limited-use-of-Privilege-level-in-AArch32-state?lang=en#chdifaab">Limited use of Privilege level in AArch32 state</a> describes the mapping between the PE modes and the Privilege levels (PLs).

###### G5.1.1.1 Alternative descriptions of the PL1&0 translation regime

The PL1&0 is described in terms of Privilege level because of the way the AArch32 PE modes map onto the Exception levels, as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-7-Security-state--Exception-levels--and-AArch32-execution-privilege/-G1-7-1-Limited-use-of-Privilege-level-in-AArch32-state?lang=en#chdifaab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-7-Security-state--Exception-levels--and-AArch32-execution-privilege/-G1-7-1-Limited-use-of-Privilege-level-in-AArch32-state?lang=en#chdifaab">Limited use of Privilege level in AArch32 state</a>. The description of this translation regime in terms of the Exception levels using depends on the current state of the PE, as follows:

- In Non-secure state, PL1 always maps to EL1, and therefore the Non-secure PL1&0 translation regime could be described as the Non-secure EL1&0 translation regime.

- In Secure state:

  - When EL3 is using AArch32, PL1 maps to EL3, and therefore under these conditions the Secure PL1&0 translation regime could be described as the Secure EL3&0 translation regime,

  - When EL3 is using AArch64, Secure PL1 maps to Secure EL1, and therefore under these conditions the Secure PL1&0 translation regime could be described as the Secure EL1&0 translation regime,

However, these descriptions all refer to the same translation regime, with the same System registers associated with its stage 1 translations. Therefore, the regime is generally referred to as the PL1&0 translation regime.

> #### Note
>
> As <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-1-About-VMSAv8-32/-G5-1-1-The-VMSAv8-32-translation-regimes?lang=en#fig_chdcfbha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-1-About-VMSAv8-32/-G5-1-1-The-VMSAv8-32-translation-regimes?lang=en#fig_chdcfbha">Figure G5-1</a> shows, stage 2 translation is supported only in Non-secure state.
