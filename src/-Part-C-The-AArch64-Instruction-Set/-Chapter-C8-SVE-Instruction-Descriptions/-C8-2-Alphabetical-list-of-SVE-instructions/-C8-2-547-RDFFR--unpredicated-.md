##### ​C8.2.547 RDFFR
(unpredicated)

##### C8.2.547 RDFFR (unpredicated)

Read the first-fault register

This instruction reads the first-fault register (`FFR`) and places the read values in the destination predicate without predication.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE

###### (FEAT_SVE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a02a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a02a" />

</div>

###### Encoding

<div>

    RDFFR  <Pd>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) then
        EndOfDecode(Decode_UNDEF);
    end;
    let d : integer = UInt(Pd);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_rdffr_p_f_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let ffr : bits(PL) = FFR{PL}();
    P{PL}(d) = ffr;

</div>
