##### ​C8.2.934
WHILEHS (predicate as counter)

##### C8.2.934 WHILEHS (predicate as counter)

While decrementing unsigned scalar higher than or same as scalar (predicate-as-counter)

This instruction generates a predicate for a group of two or four vectors that starting from the highest numbered element of the group is true while the decrementing value of the first, unsigned scalar operand is higher than or the same as the second scalar operand and false thereafter down to the lowest numbered element of the group.

If the second scalar operand is equal to the minimum unsigned integer value, then a condition that includes an equality test can never fail and the result will be an all-true predicate.

The full width of the scalar operands is significant for the purposes of comparison, and the full width first operand is decremented by one for each destination predicate element, irrespective of the predicate result element size.

The predicate result is placed in the predicate destination register using the predicate-as-counter encoding. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

###### SVE2

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5fc?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5fc" />

</div>

###### Encoding

<div>

    WHILEHS  <PNd>.<T>, <Xn>, <Xm>, <vl>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let rsize : integer{} = 64;
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let d : integer = UInt(‘1’::PNd);
    let unsigned : boolean = TRUE;
    let invert : boolean = TRUE;
    let op : CmpOp = Cmp_GE;
    let width : integer = 2 << UInt(vl);

</div>

###### Assembler Symbols

\<PNd\>  
<a href="" id="isa_whilehs_pn_rr_pnd">​</a>

Is the name of the destination scalable predicate register PN8-PN15, with predicate-as-counter encoding, encoded as “PNd” plus 8.

<!-- -->

\<T\>  
<a href="" id="isa_whilehs_pn_rr_t__72">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Xn\>  
<a href="" id="isa_whilehs_pn_rr_xn__4">​</a>

Is the 64-bit name of the first source general-purpose register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_whilehs_pn_rr_xm__6">​</a>

Is the 64-bit name of the second source general-purpose register, encoded in the “Rm” field.

<!-- -->

\<vl\>  
<a href="" id="isa_whilehs_pn_rr_vl">​</a>

Is the vl specifier, encoded in “vl”:

| **vl** | **\<vl\>** |
|--------|------------|
| `0`    | `VLx2`     |
| `1`    | `VLx4`     |

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SVE2p1) then
        CheckSVEEnabled();
    else
        CheckStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = width * (VL DIV esize);
    var operand1 : bits(rsize) = X{rsize}(n);
    let operand2 : bits(rsize) = X{rsize}(m);
    var result : bits(PL);
    var last : boolean = TRUE;
    var count : integer = 0;
    let element2 : integer = if unsigned then UInt(operand2) else SInt(operand2);
    for e = elements-1 downto 0 do
        var cond : boolean;
        let element1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
        case op of
            when Cmp_GT => cond = (element1 >  element2);
            when Cmp_GE => cond = (element1 >= element2);
        end;
        last = last && cond;
        if last then count = count + 1; end;
        operand1 = operand1 - 1;
    end;
    result = EncodePredCount{PL}(esize, elements, count, invert);
    PSTATE.[N,Z,C,V] = PredCountTest(elements, count, invert);
    P{PL}(d) = result;

</div>
