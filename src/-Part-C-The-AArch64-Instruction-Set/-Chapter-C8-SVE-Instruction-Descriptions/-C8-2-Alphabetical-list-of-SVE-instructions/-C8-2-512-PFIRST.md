##### ​C8.2.512
PFIRST

##### C8.2.512 PFIRST

Set the First active predicate element to true

This instruction sets the First active element in the destination predicate to true, otherwise elements from the source predicate are passed through unchanged. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aef5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aef5" />

</div>

###### Encoding

<div>

    PFIRST  <Pdn>.B, <Pg>, <Pdn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8;
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Pdn);

</div>

###### Assembler Symbols

\<Pdn\>  
<a href="" id="isa_pfirst_p_p_p_pdn">​</a>

Is the name of the source and destination scalable predicate register, encoded in the “Pdn” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_pfirst_p_p_p_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    var result : bits(PL) = P{PL}(dn);
    var first : integer = -1;
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) && first == -1 then
            first = e;
        end;
    end;
    if first >= 0 then
        result[(psize * first) +: psize] = ZeroExtend{psize}(‘1’);
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
    P{PL}(dn) = result;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.
