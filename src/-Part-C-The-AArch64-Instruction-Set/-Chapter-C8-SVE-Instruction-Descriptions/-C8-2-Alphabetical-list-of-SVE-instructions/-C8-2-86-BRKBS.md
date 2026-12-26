##### ​C8.2.86
BRKBS

##### C8.2.86 BRKBS

Break before first true condition, setting the condition flags

This instruction sets the destination predicate elements up to but not including the First active and true source element to true, then sets subsequent elements to false. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

###### Setting the condition flags

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89df0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89df0" />

</div>

###### Encoding

<div>

    BRKBS  <Pd>.B, <Pg>/Z, <Pn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Pn);
    let d : integer = UInt(Pd);
    let merging : boolean = FALSE;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_brkbs_p_p_p_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_brkbs_p_p_p_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_brkbs_p_p_p_pn__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(PL) = P{PL}(n);
    let operand2 : bits(PL) = if merging then P{PL}(d) else Zeros{PL};
    var break : boolean = FALSE;
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        let element : boolean = ActivePredicateElement{PL}(operand, e, esize);
        if ActivePredicateElement{PL}(mask, e, esize) then
            break = break || element;
            let pbit : bit = if !break then ‘1’ else ‘0’;
            result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(pbit));
        elsif merging then
            let pbit : bit = PredicateElement{PL}(operand2, e, esize);
            result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(pbit));
        else
            result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(‘0’));
        end;
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
    P{PL}(d) = result;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.
