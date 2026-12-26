##### ​C8.2.511
PFALSE

##### C8.2.511 PFALSE

Set all predicate elements to false

This instruction sets all elements in the destination predicate to false.

For programmer convenience, an assembler must also accept predicate-as-counter register name for the destination predicate register.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fdc?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fdc" />

</div>

###### Encoding

<div>

    PFALSE  <Pd>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let d : integer = UInt(Pd);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_pfalse_p_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    P{PL}(d) = Zeros{PL};

</div>
