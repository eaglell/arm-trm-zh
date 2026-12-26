##### ​C8.2.933
WHILEHS (predicate)

##### C8.2.933 WHILEHS (predicate)

While decrementing unsigned scalar higher than or same as scalar

This instruction generates a predicate that starting from the highest numbered element is true while the decrementing value of the first, unsigned scalar operand is higher than or the same as the second scalar operand and false thereafter down to the lowest numbered element.

If the second scalar operand is equal to the minimum unsigned integer value, then a condition that includes an equality test can never fail and the result will be an all-true predicate.

The full width of the scalar operands is significant for the purposes of comparison, and the full width first operand is decremented by one for each destination predicate element, irrespective of the predicate result element size. The first general-purpose source register is not itself updated.

The predicate result is placed in the predicate destination register. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac62?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac62" />

</div>

###### Encoding

<div>

    WHILEHS  <Pd>.<T>, <R><n>, <R><m>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let rsize : integer{} = 32 << UInt(sf);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let d : integer = UInt(Pd);
    let unsigned : boolean = TRUE;
    let op : CmpOp = Cmp_GE;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_whilehs_p_p_rr_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_whilehs_p_p_rr_t__71">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<R\>  
<a href="" id="isa_whilehs_p_p_rr_r__10">​</a>

Is a width specifier, encoded in “sf”:

| **sf** | **\<R\>** |
|--------|-----------|
| `0`    | `W`       |
| `1`    | `X`       |

<!-- -->

\<n\>  
<a href="" id="isa_whilehs_p_p_rr_n__5">​</a>

Is the number \[0-30\] of the source general-purpose register or the name ZR (31), encoded in the “Rn” field.

<!-- -->

\<m\>  
<a href="" id="isa_whilehs_p_p_rr_m__3">​</a>

Is the number \[0-30\] of the source general-purpose register or the name ZR (31), encoded in the “Rm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = Ones{PL};
    var operand1 : bits(rsize) = X{rsize}(n);
    let operand2 : bits(rsize) = X{rsize}(m);
    var result : bits(PL);
    var last : boolean = TRUE;
    let psize : integer{} = esize DIV 8;
    let element2 : integer = if unsigned then UInt(operand2) else SInt(operand2);
    for e = elements-1 downto 0 do
        let element1 : integer = if unsigned then UInt(operand1) else SInt(operand1);
        var cond : boolean;
        case op of
            when Cmp_GT => cond = (element1 >  element2);
            when Cmp_GE => cond = (element1 >= element2);
        end;
        last = last && cond;
        let pbit : bit = if last then ‘1’ else ‘0’;
        result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(pbit));
        operand1 = operand1 - 1;
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
    P{PL}(d) = result;

</div>
