##### ​D8.16.1
TLB behavior at reset

##### D8.16.1 TLB behavior at reset

<div class="documents-inline-definition-list">

I <sub>GWZWM</sub>  
<div id="gwzwm">

When a reset occurs, an implementation is not required to automatically invalidate a TLB.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BQCDZ</sub>  
<div id="bqcdz">

When a reset occurs, a TLB is affected in all of the following ways:

- All TLBs reset to an <span class="small">IMPLEMENTATION DEFINED</span> state that might be <span class="small">UNKNOWN</span>.

- It is <span class="small">IMPLEMENTATION DEFINED</span> whether a specific TLB invalidation routine is required to invalidate a TLB before translation is enabled after a reset.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HXRSY</sub>  
<div id="hxrsy">

For the ELx reset is taken to, when a reset occurs, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.M is reset to 0. For the translation regime controlled by that <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.M bit, when <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.M is 0, TLB contents have no effect on address translation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QNFHZ</sub>  
<div id="qnfhz">

If an implementation requires a specific TLB invalidation routine, then all of the following apply:

- The routine is <span class="small">IMPLEMENTATION DEFINED</span>.

- The implementation documentation is required to clearly document the routine.

- Arm recommends that the routine is based on the TLB maintenance instructions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WVKXW</sub>  
<div id="wvkxw">

On a Cold reset or Warm reset, an implementation might require TLBs to maintain their contents from before the reset, including one or more of the following reasons:

- Power management.

- Debug requirements.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WZHDM</sub>  
<div id="wzhdm">

For more information on the TLB maintenance instructions used in a TLB invalidation routine, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-6-TLB-maintenance-instructions?lang=en#mdsec_tlb_maintenance_instructions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-6-TLB-maintenance-instructions?lang=en#mdsec_tlb_maintenance_instructions">TLB maintenance instructions</a>.

</div>

</div>
