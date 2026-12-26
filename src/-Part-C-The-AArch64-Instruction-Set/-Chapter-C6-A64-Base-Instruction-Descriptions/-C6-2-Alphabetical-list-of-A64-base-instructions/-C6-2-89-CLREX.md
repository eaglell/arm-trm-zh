##### ​C6.2.89 CLREX

##### C6.2.89 CLREX

Clear exclusive

This instruction clears the local monitor of the executing PE.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afae?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afae" />

</div>

###### Encoding

<div>

    CLREX  {#<imm>}

</div>

###### Decode for this encoding

    // CRm field is ignored

###### Assembler Symbols

\<imm\>  
<a href="" id="isa_clrex_option">​</a>

Is an optional 4-bit unsigned immediate, in the range 0 to 15, defaulting to 15 and encoded in the “CRm” field.

###### Operation

<div>

    ClearExclusiveLocal(ProcessorID());

</div>
