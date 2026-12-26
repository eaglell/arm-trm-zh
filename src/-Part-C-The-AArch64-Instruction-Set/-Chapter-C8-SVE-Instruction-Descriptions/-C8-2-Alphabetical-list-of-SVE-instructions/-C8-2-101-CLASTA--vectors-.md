##### ​C8.2.101
CLASTA (vectors)

##### C8.2.101 CLASTA (vectors)

Conditionally extract element after last to vector register

This instruction extracts the element after the Last active element, or if the Last active element is the final element it extracts element zero, from the second source vector register, and then replicates the extracted element to destructively fill the destination and first source vector. If there are no Active elements, the destination and source vector are unmodified.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e1c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e1c" />

</div>

###### Encoding

<div>

    CLASTA  <Zdn>.<T>, <Pg>, <Zdn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Zdn);
    let m : integer = UInt(Zm);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_clasta_z_p_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_clasta_z_p_zz_t__3">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_clasta_z_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_clasta_z_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    var last : integer = LastActiveElement{PL}(mask, esize);
    if last < 0 then
        result = operand1;
    else
        last = last + 1;
        if last >= elements then last = 0; end;
        for e = 0 to elements-1 do
            result = SetElem{VL, esize}(result, e, GetElem{esize, VL}(operand2, last));
        end;
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
