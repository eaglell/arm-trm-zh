##### ​C8.2.160
FADDA

##### C8.2.160 FADDA

Floating-point add strictly-ordered reduction, accumulating in scalar

This instruction adds the floating-point values in a SIMD&FP scalar source and all active lanes of the vector source and destructively places the result in the SIMD&FP scalar source register. Vector elements are processed strictly in order from low to high, with the scalar source providing the initial value. Inactive elements in the source vector are ignored.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE

###### (FEAT_SVE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fcd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fcd" />

</div>

###### Encoding

<div>

    FADDA  <V><dn>, <Pg>, <V><dn>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Vdn);
    let m : integer = UInt(Zm);

</div>

###### Assembler Symbols

\<V\>  
<a href="" id="isa_fadda_v_p_z_v__4">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<V\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<dn\>  
<a href="" id="isa_fadda_v_p_z_dn__2">​</a>

Is the number \[0-31\] of the source and destination SIMD&FP register, encoded in the “Vdn” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_fadda_v_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fadda_v_p_z_zm__5">​</a>

Is the name of the source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<T\>  
<a href="" id="isa_fadda_v_p_z_t__43">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(esize) = V{esize}(dn);
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    var result : bits(esize) = operand1;
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element : bits(esize) = GetElem{esize, VL}(operand2, e);
            result = FPAdd{esize}(result, element, FPCR());
        end;
    end;
    V{esize}(dn) = result;

</div>
