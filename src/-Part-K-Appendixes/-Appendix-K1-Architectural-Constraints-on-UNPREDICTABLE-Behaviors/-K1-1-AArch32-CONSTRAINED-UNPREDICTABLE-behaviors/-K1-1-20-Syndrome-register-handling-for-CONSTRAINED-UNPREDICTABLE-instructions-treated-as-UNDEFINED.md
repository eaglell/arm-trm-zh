##### ​K1.1.20 Syndrome register handling for
CONSTRAINED UNPREDICTABLE instructions treated as
UNDEFINED

##### K1.1.20 Syndrome register handling for <span class="small">CONSTRAINED UNPREDICTABLE</span> instructions treated as <span class="small">UNDEFINED</span>

When a <span class="small">CONSTRAINED UNPREDICTABLE</span> instruction is treated as <span class="small">UNDEFINED</span>, this generates an exception:

- If this exception is taken to an Exception level that is using AArch64, then <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a> is <span class="small">UNKNOWN</span>.

- If this exception is taken to EL2 and EL2 is using AArch32, then the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-74-HSR--Hyp-Syndrome-Register?lang=en#reg_aarch32_hsr">HSR</a> is unknown.

> #### Note
>
> The value written to ESR or HSR must be consistent with a value that could be created as the result of an exception from the same Exception level that generated the exception, but resulted from a situation that is not <span class="small">CONSTRAINED UNPREDICTABLE</span> at that Exception level. This is to avoid a possible privilege violation.
