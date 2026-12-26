##### ​C6.2.395 STCPH

##### C6.2.395 STCPH

Store concurrent priority hint

This instruction signals to the memory system that if the next instruction in program order generates an Explicit Memory Write Effect, then there is a performance benefit if that Explicit Memory Write Effect is sequenced before Memory Effects from other threads of execution in the coherence order to the same location. For atomic instructions, there is a performance benefit if the corresponding Explicit Memory Read Effect is sequenced before Memory Effects from other threads of execution in the coherence order to the same location. This includes cases in which any instruction that conditionally performs a write generates an Explicit Memory Read Effect before it is known whether the write is performed.

###### System

###### (FEAT_CMH)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7b4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7b4" />

</div>

###### Encoding

<div>

    STCPH

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_CMH) then EndOfDecode(Decode_NOP); end;

</div>

###### Operation

<div>

    Hint_StoreConcurrentPriority();

</div>
