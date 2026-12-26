##### ​D8.5.5 Use of the Contiguous bit with
hardware updates to the translation tables

##### D8.5.5 Use of the Contiguous bit with hardware updates to the translation tables

<div class="documents-inline-definition-list">

R <sub>XDPXQ</sub>  
<div id="xdpxq">

When hardware updates any of the AF, AP\[2\] or S2AP\[1\] either of the AF or AP\[2\] bits, then the update applies to a single translation table entry.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LCGVS</sub>  
<div id="lcgvs">

If hardware updates a translation table entry, and if the Contiguous bit in that entry is 1, then the members in a group of contiguous translation table entries can have different AF, AP\[2\], and S2AP\[1\] values.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GPHKF</sub>  
<div id="gphkf">

If all of the following apply, then the architecture does not require a hardware update of the AF:

- An access is to a location translated by an entry that has the Contiguous bit set to 1.

- At least one descriptor in the set of contiguous translation table entries has AF set to 1.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JKCXG</sub>  
<div id="jkcxg">

If all of the following apply, then the architecture does not require a hardware update of the AP\[2\] or S2AP\[1\] bit:

- A write is done to a location translated by a descriptor that has the Contiguous bit set to 1.

- The corresponding AP\[2\] or S2AP\[1\] bit in at least one descriptor in the set of contiguous translation table entries indicates that the entry is dirty.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QDCMP</sub>  
<div id="qdcmp">

The Contiguous bit permits, but does not require, hardware to hold a single entry in a TLB for the set of translation table entries in the group, and to have updated only one or more of the AF and the AP\[2\] bit or S2AP\[1\] bit in the single translation table entry that resulted in the TLB entry.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NFFSV</sub>  
<div id="nffsv">

Software is required to combine the AF values and AP\[2\] or S2AP\[1\] values across all translation table entries in a contiguous group to determine whether any of the entries have been accessed or are dirty.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QKKDC</sub>  
<div id="qkkdc">

For more information on the Contiguous bit, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-7-Other-descriptor-fields/-D8-7-1-The-Contiguous-bit?lang=en#mdsec_the_contiguous_bit">The Contiguous bit</a>.

</div>

</div>
