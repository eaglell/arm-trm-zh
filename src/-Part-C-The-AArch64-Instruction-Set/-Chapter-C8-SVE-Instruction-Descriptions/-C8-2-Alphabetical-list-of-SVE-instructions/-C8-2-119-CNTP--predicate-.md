##### ​C8.2.119 CNTP
(predicate)

##### C8.2.119 CNTP (predicate)

Set scalar to count of true predicate elements

This instruction determines the number of Active and true elements in the source predicate and places the scalar result in the destination general-purpose register. Inactive predicate elements are not counted.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a0d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a0d" />

</div>

###### Encoding

<div>

    CNTP  <Xd>, <Pg>, <Pn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Pn);
    let d : integer = UInt(Rd);

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_cntp_r_p_p_xd__2">​</a>

Is the 64-bit name of the destination general-purpose register, encoded in the “Rd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_cntp_r_p_p_pg__2">​</a>

Is the name of the governing scalable predicate register, encoded in the “Pg” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_cntp_r_p_p_pn__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pn” field.

<!-- -->

\<T\>  
<a href="" id="isa_cntp_r_p_p_t__26">​</a>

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
    var sum : bits(64) = Zeros{64};
    for e = 0 to elements-1 do
        if (ActivePredicateElement{PL}(mask, e, esize)
             && ActivePredicateElement{PL}(operand, e, esize)) then
            sum = sum + 1;
        end;
    end;
    X{64}(d) = sum;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
