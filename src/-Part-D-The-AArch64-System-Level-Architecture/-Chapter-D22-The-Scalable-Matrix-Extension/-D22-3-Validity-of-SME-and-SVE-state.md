#### ​D22.3 Validity of SME and SVE
state

#### D22.3 Validity of SME and SVE state

<div class="documents-inline-definition-list">

I <sub>VBJBR</sub>  
<div id="vbjbr">

The Effective value of PSTATE.SM and the value of PSTATE.ZA configure whether SME architectural state is valid and accessible.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WFHKZ</sub>  
<div id="wfhkz">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>.SMEN, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>.{TSM, SMEN}, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a>.ESM configure whether SME-related instructions can be executed or are trapped.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KKFXN</sub>  
<div id="kkfxn">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#smcr_elx">SMCR_ELx</a>.EZT0 configures whether SME2 instructions that access the ZT0 register can be executed or are trapped.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XCCXW</sub>  
<div id="xccxw">

The controls for trapping SME-related instructions and the controls for the validity of SME architectural state are independent.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JGRTR</sub>  
<div id="jgrtr">

Because the trap and architectural state validity are controlled independently, the following scenarios are all permissible:

- Instructions trap, state invalid.

  - For example, an OS traps the first usage of SME-related instructions by a process.

- Instructions trap, state valid.

  - For example, a process was running with valid SME architectural state and an OS configures traps to detect when the next usage of SME architectural state occurs.

  - Enabling the trap does not affect or corrupt the SME architectural state.

- Instructions permitted, state invalid.

  - For example, a process is permitted to execute SME-related instructions but is currently not running in *Streaming SVE mode*. SME data-processing instructions which access SVE vector or predicate registers are *illegal* and are trapped, but SVE instructions operate on the Non-streaming SVE register state. The process can execute an `SMSTART` instruction to enter *Streaming SVE mode*.

  - For example, a process is running in *Streaming SVE mode*, but has not enabled access to the ZA storage. SME instructions that access ZA are *illegal* and are trapped, but the process can execute an `SMSTART` instruction to enable access to the ZA storage.

- Instructions permitted, state valid.

  - For example, a process is running in *Streaming SVE mode*, and has enabled access to ZA storage.

</div>

</div>
