##### ​C6.2.33 AXFLAG

##### C6.2.33 AXFLAG

Convert floating-point condition flags from Arm to external format

This instruction converts the state of the PSTATE.{N,Z,C,V} flags from a form representing the result of an Arm floating-point scalar compare instruction to an alternative representation required by some software.

###### System

###### (FEAT_FlagM2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab60?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab60" />

</div>

###### Encoding

<div>

    AXFLAG

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FlagM2) then EndOfDecode(Decode_UNDEF); end;

</div>

###### Operation

<div>

    let z : bit = PSTATE.Z OR PSTATE.V;
    let c : bit = PSTATE.C AND NOT PSTATE.V;
    PSTATE.[N,Z,C,V] = ‘0’ :: z :: c :: ‘0’;

</div>
