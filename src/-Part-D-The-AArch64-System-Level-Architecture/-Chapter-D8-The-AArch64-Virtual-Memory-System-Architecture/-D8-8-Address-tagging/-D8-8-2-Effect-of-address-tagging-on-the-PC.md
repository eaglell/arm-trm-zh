##### ​D8.8.2 Effect of address tagging on the
PC

##### D8.8.2 Effect of address tagging on the PC

<div class="documents-inline-definition-list">

I <sub>WKJBM</sub>  
<div id="wkjbm">

This section describes how the top byte of an address is considered when address tagging is enabled and an address is propagated to the PC for a branch, procedure return, exception, or exception return occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BBQKQ</sub>  
<div id="bbqkq">

For a stage 1 translation that supports a single VA range, if address tagging for instruction accesses is enabled in an Exception level, ELx, then bits\[63:56\] of the address loaded into the PC are forced to `0x00` in all of the following cases:

- A branch or procedure return within ELx.

- An exception is taken to ELx.

- When an exception return does not generate an Illegal exception return, any exception return to ELx.

- Exiting from Debug state to ELx.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FWHLV</sub>  
<div id="fwhlv">

For a stage 1 translation that supports two VA ranges, if address tagging for instruction accesses is enabled in an Exception level, ELx, then bits\[63:56\] of the address loaded into the PC are a sign-extension of address bit\[55\] in all of the following cases:

- A branch or procedure return within ELx.

- An exception is taken to ELx.

- When an exception return does not generate an Illegal exception return, any exception return to ELx.

- Exiting from Debug state to ELx.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CCGCS</sub>  
<div id="ccgcs">

If the value of the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#spsr_elx">SPSR_ELx</a>.M\[4\] bit of the saved process state is 1 when an Illegal exception return occurs, indicating a return to AArch32 state, then PC bits\[63:32\] are <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WGTRC</sub>  
<div id="wgtrc">

When address tagging is enabled and an address causes a Data Abort or a *Watchpoint exception*, the address tag is included in the VA returned in the FAR.

</div>

</div>
