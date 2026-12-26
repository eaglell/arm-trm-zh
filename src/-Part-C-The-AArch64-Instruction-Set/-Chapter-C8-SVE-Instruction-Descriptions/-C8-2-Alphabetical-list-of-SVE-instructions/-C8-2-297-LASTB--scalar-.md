##### ​C8.2.297
LASTB (scalar)

##### C8.2.297 LASTB (scalar)

Extract last element to general-purpose register

This instruction extracts the Last active element to a general-purpose register. If there is an Active element, the Last active element from the final source vector register is extracted. If there are no Active elements, the highest-numbered element is extracted. Then the extracted element is zero-extended and placed in the destination general-purpose register.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a775?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a775" />

</div>

###### Encoding

<div>

    LASTB  <R><d>, <Pg>, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let rsize : integer{} = if esize < 64 then 32 else 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Rd);

</div>

###### Assembler Symbols

\<R\>  
<a href="" id="isa_lastb_r_p_z_r__9">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<R\>** |
|----------|-----------|
| `00`     | `W`       |
| `01`     | `W`       |
| `10`     | `W`       |
| `11`     | `X`       |

<!-- -->

\<d\>  
<a href="" id="isa_lastb_r_p_z_d__4">​</a>

Is the number \[0-30\] of the destination general-purpose register or the name ZR (31), encoded in the “Rd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_lastb_r_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_lastb_r_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<T\>  
<a href="" id="isa_lastb_r_p_z_t__61">​</a>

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
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(rsize);
    var last : integer = LastActiveElement{PL}(mask, esize);
    if last < 0 then last = elements - 1; end;
    result = ZeroExtend{rsize}(GetElem{esize, VL}(operand, last));
    X{rsize}(d) = result;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
