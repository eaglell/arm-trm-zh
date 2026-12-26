##### ​D7.4.2
Memory encryption block size

##### D7.4.2 Memory encryption block size

<div class="documents-inline-definition-list">

I <sub>ZQSGL</sub>  
<div id="zqsgl">

The block size that memory encryption engines use to encrypt data depends on the algorithm. A memory write to a location updates the entire encryption data block.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LTWYZ</sub>  
<div id="ltwyz">

A memory encryption data block size is not permitted to be larger than the smallest supported translation granule size.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RGMPP</sub>  
<div id="rgmpp">

Two or more memory writes with different MECID values to locations within the same smallest supported translation granule can corrupt the entire granule.

</div>

</div>
