##### ​C6.2.173 HINTE

##### C6.2.173 HINTE

Hint instruction (extended)

This instruction is the extended instruction set space that is reserved for future architectural hint instructions. The encodings described here are not allocated in this revision of the architecture, and behave as NOPs. These encodings might be allocated to other hint functionality in future revisions of the architecture and therefore must not be used by software.

###### System

###### (FEAT_HINTE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a77f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a77f" />

</div>

###### Encoding

Applies when `(!(L == '0' && imm3 == '011' && Rt == '11111'))`

<div>

    HINTE  #<imm16>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_HINTE) then EndOfDecode(Decode_UNDEF); end;

</div>

###### Assembler Symbols

\<imm16\>  
<a href="" id="isa_hinte_imm__hinte">​</a>

Is a 16-bit unsigned immediate, in the range 0 to 65535, excluding the values 12319 to 16383 in increments of 32, encoded in the “L:imm3:imm7:Rt” fields.

###### Operation

<div>

    ExecuteAsNOP();

</div>
