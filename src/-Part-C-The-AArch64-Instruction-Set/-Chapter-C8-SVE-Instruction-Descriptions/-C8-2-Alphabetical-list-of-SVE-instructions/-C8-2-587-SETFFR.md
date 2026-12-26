##### ​C8.2.587
SETFFR

##### C8.2.587 SETFFR

Initialize the first-fault register to all true

This instruction initializes the first-fault register (`FFR`) to all true prior to a sequence of first-fault or non-fault loads. This instruction is unpredicated.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE

###### (FEAT_SVE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a451?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a451" />

</div>

###### Encoding

<div>

    SETFFR

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) then
        EndOfDecode(Decode_UNDEF);
    end;

</div>

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    FFR{PL}() = Ones{PL};

</div>
