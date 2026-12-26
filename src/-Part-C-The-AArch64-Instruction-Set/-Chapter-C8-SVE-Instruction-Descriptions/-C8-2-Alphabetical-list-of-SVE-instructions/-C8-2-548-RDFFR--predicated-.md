##### ​C8.2.548
RDFFR (predicated)

##### C8.2.548 RDFFR (predicated)

Return predicate of successfully loaded elements

This instruction reads the first-fault register (`FFR`) and places Active elements in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction does not set the condition flags.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### Not setting the condition flags

###### (FEAT_SVE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac35?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac35" />

</div>

###### Encoding

<div>

    RDFFR  <Pd>.B, <Pg>/Z

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) then
        EndOfDecode(Decode_UNDEF);
    end;
    let g : integer = UInt(Pg);
    let d : integer = UInt(Pd);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_rdffr_p_p_f_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_rdffr_p_p_f_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let mask : bits(PL) = P{PL}(g);
    let ffr : bits(PL) = FFR{PL}();
    let result : bits(PL) = ffr AND mask;
    P{PL}(d) = result;

</div>
