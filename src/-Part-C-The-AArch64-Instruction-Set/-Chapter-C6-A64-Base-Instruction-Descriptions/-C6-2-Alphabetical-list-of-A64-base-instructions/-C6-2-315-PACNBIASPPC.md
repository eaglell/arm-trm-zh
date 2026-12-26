##### ​C6.2.315
PACNBIASPPC

##### C6.2.315 PACNBIASPPC

Pointer Authentication Code for return address, using key A, not a branch target

This instruction calculates and inserts a Pointer Authentication Code for an instruction address, using two modifiers and key A.

The address is in X30.

The first modifier is in SP.

The second modifier is the value of PC.

###### Integer

###### (FEAT_PAuth_LR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b242?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b242" />

</div>

###### Encoding

<div>

    PACNBIASPPC

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;
    let d : integer = 30;

</div>

###### Operation

<div>

    X{64}(d) = AddPACIA2(X{64}(d), SP{64}(), PC64());

</div>
