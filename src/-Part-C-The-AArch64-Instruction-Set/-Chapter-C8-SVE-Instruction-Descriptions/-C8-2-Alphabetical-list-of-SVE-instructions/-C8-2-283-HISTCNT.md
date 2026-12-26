##### ​C8.2.283
HISTCNT

##### C8.2.283 HISTCNT

Count matching elements in vector

This instruction compares each Active 32 or 64-bit element of the first source vector with all Active elements with an element number less than or equal to its own in the second source vector, and places the count of matching elements in the corresponding element of the destination vector. Inactive elements in the destination vector are set to zero.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE2

###### (FEAT_SVE2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b330?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b330" />

</div>

###### Encoding

<div>

    HISTCNT  <Zd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) then EndOfDecode(Decode_UNDEF); end;
    if size IN {‘0x’} then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let d : integer = UInt(Zd);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_histcnt_z_p_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_histcnt_z_p_zz_t__11">​</a>

Is the size specifier, encoded in “size\<0\>”:

| **size\<0\>** | **\<T\>** |
|---------------|-----------|
| `0`           | `S`       |
| `1`           | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_histcnt_z_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_histcnt_z_p_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_histcnt_z_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    var result : bits(VL);
    for e = 0 to elements-1 do
        var count : integer = 0;
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
            for i = 0 to e do
                if ActivePredicateElement{PL}(mask, i, esize) then
                    let element2 : bits(esize) = GetElem{esize, VL}(operand2, i);
                    if element1 == element2 then
                        count = count + 1;
                    end;
                end;
            end;
        end;
        result = SetElem{VL, esize}(result, e, count[esize-1:0]);
    end;
    Z{VL}(d) = result;

</div>
