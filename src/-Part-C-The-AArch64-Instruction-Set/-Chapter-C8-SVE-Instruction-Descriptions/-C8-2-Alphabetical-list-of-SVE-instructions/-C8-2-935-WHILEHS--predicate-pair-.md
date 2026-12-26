##### ​C8.2.935
WHILEHS (predicate pair)

##### C8.2.935 WHILEHS (predicate pair)

While decrementing unsigned scalar higher than or same as scalar (pair of predicates)

This instruction generates a pair of predicates that starting from the highest numbered element of the pair is true while the decrementing value of the first, unsigned scalar operand is higher than or the same as the second scalar operand and false thereafter down to the lowest numbered element of the pair.

If the second scalar operand is equal to the minimum unsigned integer value, then a condition that includes an equality test can never fail and the result will be an all-true predicate.

The full width of the scalar operands is significant for the purposes of comparison, and the full width first operand is decremented by one for each destination predicate element, irrespective of the predicate result element size. The first general-purpose source register is not itself updated.

The lower-numbered elements are placed in the first predicate destination register, and the higher-numbered elements in the second predicate destination register. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

###### SVE2

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a007?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a007" />

</div>

###### Encoding

<div>

    WHILEHS  { <Pd1>.<T>, <Pd2>.<T> }, <Xn>, <Xm>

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
    let d0 : integer = UInt(Pd::‘0’);
    let d1 : integer = UInt(Pd::‘1’);
    let unsigned : boolean = TRUE;
    let op : CmpOp = Cmp_GE;

</div>

###### Assembler Symbols

\<Pd1\>  
<a href="" id="isa_whilehs_pp_rr_pd1__2">​</a>

Is the name of the first destination scalable predicate register, encoded as “Pd” times 2.

<!-- -->

\<T\>  
<a href="" id="isa_whilehs_pp_rr_t__71">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pd2\>  
<a href="" id="isa_whilehs_pp_rr_pd2__2">​</a>

Is the name of the second destination scalable predicate register, encoded as “Pd” times 2 plus 1.

<!-- -->

\<Xn\>  
<a href="" id="isa_whilehs_pp_rr_xn__4">​</a>

Is the 64-bit name of the first source general-purpose register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_whilehs_pp_rr_xm__6">​</a>

Is the 64-bit name of the second source general-purpose register, encoded in the “Rm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL*2) = Ones{PL*2};
    var operand1 : bits(rsize) = X{rsize}(n);
    let operand2 : bits(rsize) = X{rsize}(m);
    var result : bits(PL*2);
    var last : boolean = TRUE;
    let psize : integer{} = esize DIV 8;
    let element2 : integer = if unsigned then UInt(operand2) else SInt(operand2);
    for e = elements * 2 - 1 downto 0 do
        let element1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
        var cond : boolean;
        case op of
            when Cmp_GT => cond = (element1 >  element2);
            when Cmp_GE => cond = (element1 >= element2);
        end;
        last = last && cond;
        let pbit : bit = if last then ‘1’ else ‘0’;
        result = SetElem{PL*2, psize}(result, e, ZeroExtend{psize}(pbit));
        operand1 = operand1 - 1;
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL*2}(mask, result, esize);
    P{PL}(d0) = result[PL-1:0];
    P{PL}(d1) = result[PL*2-1:PL];

</div>
