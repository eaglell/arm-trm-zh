##### ​C8.2.87
BRKN

##### C8.2.87 BRKN

Propagate break to next partition

This instruction propagates break to next partition. If the Last active element of the first source predicate is false, then the destination predicate is set to all-false. Otherwise, the destination and second source predicates are left unchanged. This instruction does not set the condition flags.

###### Not setting the condition flags

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d74?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d74" />

</div>

###### Encoding

<div>

    BRKN  <Pdm>.B, <Pg>/Z, <Pn>.B, <Pdm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Pn);
    let dm : integer = UInt(Pdm);

</div>

###### Assembler Symbols

\<Pdm\>  
<a href="" id="isa_brkn_p_p_pp_pdm">​</a>

Is the name of the second source and destination scalable predicate register, encoded in the “Pdm” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_brkn_p_p_pp_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_brkn_p_p_pp_pn__2">​</a>

Is the name of the first source scalable predicate register, encoded in the “Pn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(PL) = P{PL}(n);
    let operand2 : bits(PL) = P{PL}(dm);
    var result : bits(PL);
    if LastActive{PL}(mask, operand1, 8) == ‘1’ then
        result = operand2;
    else
        result = Zeros{PL};
    end;
    P{PL}(dm) = result;

</div>
