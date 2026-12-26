##### ​C8.2.880
UQINCP (vector)

##### C8.2.880 UQINCP (vector)

Unsigned saturating increment vector by count of true predicate elements

This instruction determines the number of true elements in the source predicate and then uses the result to increment all destination vector elements. The results are saturated to the element unsigned integer range.

The predicate size specifier may be omitted in assembler source code, but this is deprecated and will be prohibited in a future release of the architecture.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f70?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f70" />

</div>

###### Encoding

<div>

    UQINCP  <Zdn>.<T>, <Pm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let m : integer = UInt(Pm);
    let dn : integer = UInt(Zdn);
    let unsigned : boolean = TRUE;

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_uqincp_z_p_z_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_uqincp_z_p_z_t__32">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pm\>  
<a href="" id="isa_uqincp_z_p_z_pm__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(PL) = P{PL}(m);
    var result : bits(VL);
    var count : integer = 0;
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(operand2, e, esize) then
            count = count + 1;
        end;
    end;
    for e = 0 to elements-1 do
        let opelt : bits(esize) = GetElem{esize, VL}(operand1, e);
        if unsigned then
            var res : bits(esize);
            (res, -) = UnsignedSatQ{esize}(UInt(opelt) + count);
            result = SetElem{VL, esize}(result, e, res);
        else
            var res : bits(esize);
            (res, -) = SignedSatQ{esize}(SInt(opelt) + count);
            result = SetElem{VL, esize}(result, e, res);
        end;
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
