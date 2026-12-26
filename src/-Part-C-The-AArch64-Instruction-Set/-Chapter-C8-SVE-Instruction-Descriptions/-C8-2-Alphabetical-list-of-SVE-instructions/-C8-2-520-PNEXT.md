##### ​C8.2.520
PNEXT

##### C8.2.520 PNEXT

Find next active predicate

This instruction constructs a loop that iterates over all true elements in the vector select predicate register. If all elements in the first source predicate register are false it determines the first true element in the vector select predicate register, otherwise it determines the next true element in the vector select predicate register that follows the last true element in the first source predicate register. All elements of the destination predicate register are set to false, except the element corresponding to the determined vector select element, if any, which is set to true. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a446?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a446" />

</div>

###### Encoding

<div>

    PNEXT  <Pdn>.<T>, <Pv>, <Pdn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let v : integer = UInt(Pv);
    let dn : integer = UInt(Pdn);

</div>

###### Assembler Symbols

\<Pdn\>  
<a href="" id="isa_pnext_p_p_p_pdn__2">​</a>

Is the name of the first source and destination scalable predicate register, encoded in the “Pdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_pnext_p_p_p_t__69">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pv\>  
<a href="" id="isa_pnext_p_p_p_pv">​</a>

Is the name of the vector select predicate register, encoded in the “Pv” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(v);
    let operand : bits(PL) = P{PL}(dn);
    var result : bits(PL) = Zeros{PL};
    let psize : integer{} = esize DIV 8;
    var next : integer = LastActiveElement{PL}(operand, esize) + 1;
    while next < elements && !ActivePredicateElement{PL}(mask, next, esize) looplimit elements do
        next = next + 1;
    end;
    if next < elements then
        result[(psize * next) +: psize] = ZeroExtend{psize}(‘1’);
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
    P{PL}(dn) = result;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the NZCV condition flags written by this instruction might be significantly delayed.
