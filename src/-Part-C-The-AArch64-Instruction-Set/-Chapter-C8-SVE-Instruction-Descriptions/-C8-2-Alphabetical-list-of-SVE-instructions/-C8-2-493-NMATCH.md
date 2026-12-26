##### ​C8.2.493
NMATCH

##### C8.2.493 NMATCH

Detect no matching elements within quadwords, setting the condition flags

This instruction compares each Active 8-bit or 16-bit element in the first source vector with all of the elements in the corresponding 128-bit segment of the second source vector. For each element in the first source vector, if no matching element is found in the corresponding segment of the second source vector, the corresponding element of the destination predicate is set to true, otherwise it is set to false. Inactive elements in the destination predicate register are set to zero.

This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa12?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa12" />

</div>

###### Encoding

<div>

    NMATCH  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(sz);
    let g : integer = UInt(Pg);
    let d : integer = UInt(Pd);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_nmatch_p_p_zz_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_nmatch_p_p_zz_t__66">​</a>

Is the size specifier, encoded in “sz”:

| **sz** | **\<T\>** |
|--------|-----------|
| `0`    | `B`       |
| `1`    | `H`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_nmatch_p_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_nmatch_p_p_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_nmatch_p_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let eltspersegment : integer{} = 128 DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let segmentbase : integer{} = e - e MOD eltspersegment;
            result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(‘1’));
            let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
            for i = segmentbase to (segmentbase + eltspersegment) - 1 do
                let element2 : bits(esize) = GetElem{esize, VL}(operand2, i);
                if element1 == element2 then
                    result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(‘0’));
                end;
            end;
        else
            result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(‘0’));
        end;
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
    P{PL}(d) = result;

</div>
