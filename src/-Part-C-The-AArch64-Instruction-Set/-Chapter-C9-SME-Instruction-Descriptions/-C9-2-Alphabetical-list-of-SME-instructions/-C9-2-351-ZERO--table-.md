##### ​C9.2.351 ZERO
(table)

##### C9.2.351 ZERO (table)

Zero ZT0

This instruction zeroes all bytes of the ZT0 register.

This instruction does not require the PE to be in Streaming SVE mode, and it is expected that this instruction will not experience a significant slowdown due to contention with other PEs that are executing in Streaming SVE mode.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8c8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8c8" />

</div>

###### Encoding

<div>

    ZERO  { ZT0 }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;

</div>

###### Operation

<div>

    CheckSMEEnabled();
    CheckSMEZT0Enabled();
    ZT0{512}() = Zeros{512};

</div>
