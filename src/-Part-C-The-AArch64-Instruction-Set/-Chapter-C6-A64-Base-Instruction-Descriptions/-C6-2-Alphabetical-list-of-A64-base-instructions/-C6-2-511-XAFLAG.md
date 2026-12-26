##### ​C6.2.511 XAFLAG

##### C6.2.511 XAFLAG

Convert floating-point condition flags from external format to Arm format

This instruction converts the state of the PSTATE.{N,Z,C,V} flags from an alternative representation required by some software to a form representing the result of an Arm floating-point scalar compare instruction.

###### System

###### (FEAT_FlagM2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f27?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f27" />

</div>

###### Encoding

<div>

    XAFLAG

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FlagM2) then EndOfDecode(Decode_UNDEF); end;

</div>

###### Operation

<div>

    let n : bit = NOT PSTATE.C AND NOT PSTATE.Z;
    let z : bit = PSTATE.Z AND PSTATE.C;
    let c : bit = PSTATE.C OR PSTATE.Z;
    let v : bit = NOT PSTATE.C AND PSTATE.Z;
    PSTATE.N = n;
    PSTATE.Z = z;
    PSTATE.C = c;
    PSTATE.V = v;

</div>
