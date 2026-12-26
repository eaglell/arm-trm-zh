##### ​K1.2.8 Syndrome register handling for
CONSTRAINED UNPREDICTABLE instructions treated as
UNDEFINED

##### K1.2.8 Syndrome register handling for <span class="small">CONSTRAINED UNPREDICTABLE</span> instructions treated as <span class="small">UNDEFINED</span>

When a <span class="small">CONSTRAINED UNPREDICTABLE</span> instruction is treated as <span class="small">UNDEFINED</span>, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a> is <span class="small">UNKNOWN</span>.

> #### Note
>
> The value written to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a> must be consistent with a value that could be created as the result of an exception from the same Exception level that generated the exception, but was the result of a situation that is not <span class="small">CONSTRAINED UNPREDICTABLE</span> at that Exception level. This is to avoid a possible privilege violation.
