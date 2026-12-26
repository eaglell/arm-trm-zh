##### ​C8.2.549
RDFFRS

##### C8.2.549 RDFFRS

Return predicate of successfully loaded elements, setting the condition flags

This instruction reads the first-fault register (`FFR`) and places Active elements in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### Setting the condition flags

###### (FEAT_SVE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89be6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89be6" />

</div>

###### Encoding

<div>

    RDFFRS  <Pd>.B, <Pg>/Z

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
<a href="" id="isa_rdffrs_p_p_f_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_rdffrs_p_p_f_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let mask : bits(PL) = P{PL}(g);
    let ffr : bits(PL) = FFR{PL}();
    let result : bits(PL) = ffr AND mask;
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, 8);
    P{PL}(d) = result;

</div>
