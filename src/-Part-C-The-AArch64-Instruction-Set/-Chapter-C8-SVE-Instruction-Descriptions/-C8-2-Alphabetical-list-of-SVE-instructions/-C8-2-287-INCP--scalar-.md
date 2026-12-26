##### ​C8.2.287 INCP
(scalar)

##### C8.2.287 INCP (scalar)

Increment scalar by count of true predicate elements

This instruction determines the number of true elements in the source predicate and then uses the result to increment the scalar destination.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a84e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a84e" />

</div>

###### Encoding

<div>

    INCP  <Xdn>, <Pm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let m : integer = UInt(Pm);
    let dn : integer = UInt(Rdn);

</div>

###### Assembler Symbols

\<Xdn\>  
<a href="" id="isa_incp_r_p_r_xdn">​</a>

Is the 64-bit name of the source and destination general-purpose register, encoded in the “Rdn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_incp_r_p_r_pm__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pm” field.

<!-- -->

\<T\>  
<a href="" id="isa_incp_r_p_r_t__31">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let operand1 : bits(64) = X{64}(dn);
    let operand2 : bits(PL) = P{PL}(m);
    var count : integer = 0;
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(operand2, e, esize) then
            count = count + 1;
        end;
    end;
    X{64}(dn) = operand1 + count;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
