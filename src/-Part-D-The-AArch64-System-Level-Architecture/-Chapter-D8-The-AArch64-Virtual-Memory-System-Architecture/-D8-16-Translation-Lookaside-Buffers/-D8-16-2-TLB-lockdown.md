##### ​D8.16.2
TLB lockdown

##### D8.16.2 TLB lockdown

<div class="documents-inline-definition-list">

R <sub>SSQZC</sub>  
<div id="ssqzc">

TLB lockdown support is <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XXDPS</sub>  
<div id="xxdps">

If an implementation supports TLB lockdown, then all of the following apply:

- The lockdown mechanism is <span class="small">IMPLEMENTATION DEFINED</span>.

- The implementation documentation is required to clearly document the interaction of the TLB lockdown mechanism with the architecture.

- A locked TLB entry is guaranteed to remain in the TLB, unless the locked TLB entry is affected by a TLB maintenance operation.

- An unlocked TLB entry is not guaranteed to remain in the TLB.

- If a translation table entry is modified, then it is not guaranteed that a locked TLB entry remains coherent with the modified translation table entry.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DXXYV</sub>  
<div id="dxxyv">

If a translation table entry is modified, then it is not guaranteed that a locked TLB entry remains incoherent with the modified translation table entry because the lockdown mechanism might permit a TLB maintenance instruction to trigger an update of the locked TLB entry.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-5-The-interaction-of-TLB-lockdown-with-TLB-maintenance-instructions?lang=en#mdsec_the_interaction_of_tlb_lockdown_with_tlb_maintenance_instructions" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-17-TLB-maintenance/-D8-17-5-The-interaction-of-TLB-lockdown-with-TLB-maintenance-instructions?lang=en#mdsec_the_interaction_of_tlb_lockdown_with_tlb_maintenance_instructions">The interaction of TLB lockdown with TLB maintenance instructions</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DSQQW</sub>  
<div id="dsqqw">

The implementation is permitted to use the reserved <span class="small">IMPLEMENTATION DEFINED</span> register encodings to implement TLB lockdown functions.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LSKYV</sub>  
<div id="lskyv">

TLB lockdown functions might include, but are not limited to, all of the following:

- Unlock all locked TLB entries.

- Prefetch a translation table entry into a specific TLB level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DSLVY</sub>  
<div id="dslvy">

If an implementation supports TLB lockdown and EL2 is enabled, then when executing at EL1 or EL0, an exception due to TLB lockdown can be routed to one of the following:

- EL1, as a Data Abort exception.

- EL2, as a Hyp Trap exception.

</div>

</div>
