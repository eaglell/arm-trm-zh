##### ​D8.17.5 The interaction of TLB lockdown
with TLB maintenance instructions

##### D8.17.5 The interaction of TLB lockdown with TLB maintenance instructions

<div class="documents-inline-definition-list">

R <sub>VGPNS</sub>  
<div id="vgpns">

If a TLB entry is locked and a TLB invalidate all instruction is executed and, if that entry was not locked the TLB invalidate all instruction would invalidate that entry, then one of the following <span class="small">IMPLEMENTATION DEFINED</span> behaviors occur:

- The locked TLB entry is not affected.

- If the TLB entry is locked or might be locked, an <span class="small">IMPLEMENTATION DEFINED</span> Data Abort exception is generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FRJSL</sub>  
<div id="frjsl">

The <span class="small">IMPLEMENTATION DEFINED</span> Data Abort on a TLB invalidate all instruction permits TLB invalidation routines to choose to invalidate a large range of addresses, without considering whether any TLB entries are locked, or to not affect locked TLB entries.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BMHZW</sub>  
<div id="bmhzw">

If a TLB entry is locked and a TLB invalidate by VA or invalidate by ASID instruction is executed and, if that entry was not locked the TLB invalidate by VA or invalidate by ASID instruction would invalidate that entry, then one of the following <span class="small">IMPLEMENTATION DEFINED</span> behaviors occur:

- The locked TLB entry is invalidated.

- The locked TLB entry is not affected.

- If the TLB entry is locked or might be locked, an <span class="small">IMPLEMENTATION DEFINED</span> Data Abort exception is generated.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FXBBY</sub>  
<div id="fxbby">

The exception syndrome definitions include a fault code for cache and TLB lockdown faults.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BCLPC</sub>  
<div id="bclpc">

If an implementation uses an abort mechanism when entries that can be locked down are not actually locked down, then all of the following are required:

- The <span class="small">IMPLEMENTATION DEFINED</span> instruction sequences that perform the required operations on entries that are not locked down are documented.

- An <span class="small">IMPLEMENTATION DEFINED</span> mechanism is documented that ensures no TLB entries are locked.

- For locked entries, one of the other specified alternatives is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DRZHY</sub>  
<div id="drzhy">

If an implementation supports TLB lockdown, then Arm recommends that <span class="small">IMPLEMENTATION DEFINED</span> TLB maintenance instruction sequences use the architecturally-defined operations to minimize the number of customized operations required.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PNDQN</sub>  
<div id="pndqn">

For more information on TLB lockdown, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-2-TLB-lockdown?lang=en#mdsec_tlb_lockdown" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-2-TLB-lockdown?lang=en#mdsec_tlb_lockdown">TLB lockdown</a>.

</div>

</div>
