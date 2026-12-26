##### ​D10.4.2
Tag Check operations

##### D10.4.2 Tag Check operations

<div class="documents-inline-definition-list">

R <sub>FDNHC</sub>  
<div id="fdnhc">

When a *Tag Checked* memory access to a memory region occurs:

- If the memory region is *Tagged*, a *Tag Check operation* is performed.

- If the memory region is *Canonically Tagged*, a *Canonical Tag Check operation* is performed.

- If the memory region is *Untagged*, no Tag Checking occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QTQDK</sub>  
<div id="qtqdk">

Bits \[59:56\] of a 64-bit VA used for a memory access are a *Logical Address Tag*.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-9-Logical-Address-Tagging?lang=en#mdsec_mte_tagging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-9-Logical-Address-Tagging?lang=en#mdsec_mte_tagging">Logical Address Tagging</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BJWLM</sub>  
<div id="bjwlm">

A *Tag Check operation* at a VA:

- Performs an implicit read of an *Allocation Tag* at the VA aligned to the *Tag Granule*.

- Compares the *Allocation Tag* with the *Logical Address Tag*.

- Generates a *Tag Check Fault* if the two tags are not equal.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VJMHZ</sub>  
<div id="vjmhz">

A *Canonical Tag Check operation* at a VA generates a *Tag Check Fault* if:

- For a translation regime where stage 1 translation supports two VA ranges the *Logical Address Tag* does not have the value:

  - `0b0000`, if the VA, bit\[55\], is 0.

  - `0b1111`, if the VA, bit\[55\], is 1.

- For a translation regime where stage 1 translation supports a single VA range, the *Logical Address Tag* does not have the value `0b0000`.

</div>

</div>
