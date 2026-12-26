##### ​D8.18.2
Instruction caches

##### D8.18.2 Instruction caches

<div class="documents-inline-definition-list">

R <sub>GXBMD</sub>  
<div id="gxbmd">

An instruction cache has all of the following properties:

- An instruction cache is accessed only as a result of an instruction fetch.

- An instruction cache is never written to by a load or store instruction.

- Cache invalidation is the only cache maintenance that can be done on an instruction cache.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XBHSB</sub>  
<div id="xbhsb">

The Arm architecture permits all of the following instruction cache implementations:

- *Physically-indexed, physically-tagged* (PIPT) instruction cache.

- *Virtually-indexed, physically-tagged* (VIPT) instruction cache.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XSPPH</sub>  
<div id="xspph">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.L1Ip field identifies the form of the instruction caches.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WNDVG</sub>  
<div id="wndvg">

If <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.DIC is 1, instruction cache maintenance is not required after overwriting instructions, including for different VA aliases of the affected Locations, regardless of the value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-41-CTR-EL0--Cache-Type-Register?lang=en#reg_aarch64_ctr_el0">CTR_EL0</a>.L1Ip.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XLZJK</sub>  
<div id="xlzjk">

For all permitted instruction cache implementations, the Arm IVIPT Extension is also implemented, which reduces instruction cache maintenance requirements to requiring maintenance only after writing new data to a PA that holds an instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QNJPN</sub>  
<div id="qnjpn">

Previous versions of the Arm architecture permitted an instruction cache option that does not implement the Arm IVIPT Extension.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GWSPL</sub>  
<div id="gwspl">

For software to be portable between implementations that might use any of the permitted instruction cache implementations, that software is required to invalidate the instruction cache whenever any condition occurs that requires instruction cache maintenance on at least one of the instruction cache types.

</div>

</div>

###### D8.18.2.1 Physically-indexed, physically-tagged instruction caches

<div class="documents-inline-definition-list">

R <sub>YXNGL</sub>  
<div id="yxngl">

For PIPT instruction caches, all of the following apply:

- If all instruction fetches to an address do not use mismatched memory attributes, then the use of address translation is transparent to any instruction fetch to the address.

- If instruction cache maintenance is done on a memory location, then the effect of that instruction cache maintenance is visible to all VA or IPA aliases of that physical memory location.

</div>

</div>

###### D8.18.2.2 Virtually-indexed, physically-tagged instruction caches

<div class="documents-inline-definition-list">

R <sub>LYZYY</sub>  
<div id="lyzyy">

For VIPT instruction caches, all of the following apply:

- If all instruction fetches to an address do not use mismatched memory attributes, then the use of address translation is transparent to any instruction fetch to the address.

- If instruction cache maintenance by address is done on a memory location, then the effect of that instruction cache maintenance is visible only to the VA supplied with the operation, and the effect of the invalidation might not be visible to any other VA or IPA aliases of that physical memory location.

- The only architecturally-guaranteed way to invalidate all VA or IPA aliases of a PA from a VIPT instruction cache is to invalidate the entire instruction cache.

</div>

</div>
