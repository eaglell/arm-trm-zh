##### ​C6.2.83 CFINV

##### C6.2.83 CFINV

Invert carry flag

This instruction inverts the value of the PSTATE.C flag.

###### System

###### (FEAT_FlagM)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2ab?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2ab" />

</div>

###### Encoding

<div>

    CFINV

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_FlagM) then EndOfDecode(Decode_UNDEF); end;

</div>

###### Operation

<div>

    PSTATE.C = NOT PSTATE.C;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
