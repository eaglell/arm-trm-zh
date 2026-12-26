##### ​C8.2.197
FIRSTP

##### C8.2.197 FIRSTP

Scalar index of first true predicate element (predicated)

This instruction determines the index of the First active and true element of the source predicate, and places the scalar result in the destination general-purpose register. If there are no Active and true elements, the destination general-purpose register is updated to the value minus one.

###### SVE2

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2b7?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2b7" />

</div>

###### Encoding

<div>

    FIRSTP  <Xd>, <Pg>, <Pn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Pn);
    let d : integer = UInt(Rd);

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_firstp_r_p_p_xd__2">​</a>

Is the 64-bit name of the destination general-purpose register, encoded in the “Rd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_firstp_r_p_p_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_firstp_r_p_p_pn__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pn” field.

<!-- -->

\<T\>  
<a href="" id="isa_firstp_r_p_p_t__26">​</a>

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
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(PL) = P{PL}(n);
    var index : integer = -1;
    for e = 0 to elements-1 do
        if (index == -1 && ActivePredicateElement{PL}(mask, e, esize) &&
              ActivePredicateElement{PL}(operand, e, esize)) then
            index = e;
        end;
    end;
    X{64}(d) = index[63:0];

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
