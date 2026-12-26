##### ​C8.2.91
BRKPB

##### C8.2.91 BRKPB

Break before first true condition, propagating from previous partition

This instruction breaks before first true condition, propagating from previous partition. If the Last active element of the first source predicate is false, then the destination predicate is set to all-false. Otherwise, the destination predicate elements up to but not including the First active and true source element are set to true, then the subsequent elements are set to false. Inactive elements in the destination predicate register are set to zero. This instruction does not set the condition flags.

###### Not setting the condition flags

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5d0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5d0" />

</div>

###### Encoding

<div>

    BRKPB  <Pd>.B, <Pg>/Z, <Pn>.B, <Pm>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Pn);
    let m : integer = UInt(Pm);
    let d : integer = UInt(Pd);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_brkpb_p_p_pp_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_brkpb_p_p_pp_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_brkpb_p_p_pp_pn__2">​</a>

Is the name of the first source scalable predicate register, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_brkpb_p_p_pp_pm__2">​</a>

Is the name of the second source scalable predicate register, encoded in the “Pm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(PL) = P{PL}(n);
    let operand2 : bits(PL) = P{PL}(m);
    var result : bits(PL);
    var last : boolean = (LastActive{PL}(mask, operand1, 8) == ‘1’);
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, 8) then
            last = last && !ActivePredicateElement{PL}(operand2, e, 8);
            let pbit : bit = if last then ‘1’ else ‘0’;
            result = SetElem{PL, 1}(result, e, pbit);
        else
            result = SetElem{PL, 1}(result, e, ‘0’);
        end;
    end;
    P{PL}(d) = result;

</div>
