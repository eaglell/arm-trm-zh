##### ​C6.2.429 STSHH

##### C6.2.429 STSHH

Store shared hint

This instruction signals to the memory system that if the next instruction in program order generates an explicit write effect, then it is to a location that one or more other threads of execution will observe, and there is a performance benefit to ensuring that the updated value from the write to that location propagates to those other observers with minimal latency.

The thread of execution on the other observers might be polling the location using load or Load-Exclusive instructions, or may have executed a `PRFM IR` instruction targeting the location.

###### System

###### (FEAT_PCDPHINT)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abf4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abf4" />

</div>

###### Encoding

<div>

    STSHH  <policy>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_PCDPHINT) then EndOfDecode(Decode_NOP); end;
    let stream : boolean = op2[0] == ‘1’;

</div>

###### Assembler Symbols

\<policy\>  
<a href="" id="isa_stshh_stshh_policy">​</a>

`<policy>` is one of:

KEEP  
Signals to the memory system that there may be a performance benefit to retaining the updated location in the local cache of the updating PE.

STRM  
Signals to the memory system that there may be a performance benefit to ensuring the updated location is not retained in the local cache of the updating PE.

| **op2\<0\>** | **\<policy\>** |
|--------------|----------------|
| `0`          | `KEEP`         |
| `1`          | `STRM`         |

###### Operation

<div>

    Hint_StoreShared(stream);

</div>
