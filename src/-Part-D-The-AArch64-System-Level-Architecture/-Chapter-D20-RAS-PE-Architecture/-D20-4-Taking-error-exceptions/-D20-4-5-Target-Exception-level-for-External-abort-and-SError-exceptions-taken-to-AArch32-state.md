##### ​D20.4.5 Target Exception level for External
abort and SError exceptions taken to AArch32 state

##### D20.4.5 Target Exception level for External abort and SError exceptions taken to AArch32 state

<div class="documents-inline-definition-list">

D <sub>WFQWP</sub>  
<div id="wfqwp">

This section is included for completeness. It repeats the definitions from this Manual and so is *non-normative*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BMBXM</sub>  
<div id="bmbxm">

The default target mode for SError and synchronous External abort exceptions taken to AArch32 state is:

- Abort mode, if taken from EL0, EL1 or EL3, including from Monitor mode.

- Hyp mode, if taken from EL2.

However:

- If EL3 is implemented, EL3 is using AArch32, and SCR.EA is `0b1`, then the target mode for SError exceptions and synchronous External abort exceptions is Monitor mode.

- Otherwise, if EL2 is implemented, EL2 is using AArch32, and the PE is in Non-secure state:

  - If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.AMO is `0b1` or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE is `0b1`, then the target mode for SError exceptions taken from EL0 and EL1 is Hyp mode, using vector offset `0x14`.

  - If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-66-HCR2--Hyp-Configuration-Register-2?lang=en#reg_aarch32_hcr2">HCR2</a>.TEA is `0b1` or <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.TGE is `0b1`, then the target mode for synchronous External abort exceptions taken from EL0 and EL1 is Hyp mode, using vector offset `0x14`.

Unless otherwise stated, vector offset `0x10` is used for SError exceptions and synchronous Data Abort exceptions, and vector offset `0x0C` is used for Prefetch Abort exceptions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CCPMY</sub>  
<div id="ccpmy">

See also <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model?lang=en#chdiehih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model?lang=en#chdiehih">The AArch32 System Level Programmers’ Model</a>.

</div>

</div>
