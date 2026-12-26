##### ​D20.4.3
Multiple SError exceptions

##### D20.4.3 Multiple SError exceptions

<div class="documents-inline-definition-list">

I <sub>CPJLW</sub>  
<div id="cpjlw">

Multiple physical and/or virtual SError exception conditions might be pending together. The architecture does not define relative priorities for asynchronous exceptions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DHKQZ</sub>  
<div id="dhkqz">

If multiple physical and/or virtual SError exception conditions are pending, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the multiple pending SError exception conditions are taken as a single SError exception.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JBQSC</sub>  
<div id="jbqsc">

On taking an SError exception for more than one SError condition:

- If the exception is taken to AArch64 state and one or more pending SError conditions would be reported as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>, then the syndrome recorded in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.ISS is <span class="small">IMPLEMENTATION DEFINED</span>.

- Otherwise, the recorded <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> applies recorded by combined effect of the errors.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GNHXJ</sub>  
<div id="gnhxj">

Any pending SError conditions that are not taken with other SError exceptions as a single SError exception remains pending after the SError exception is taken.

</div>

</div>
